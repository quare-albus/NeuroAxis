#!/usr/bin/env python3
"""Build NeuroAxis's surface-based Brodmann atlas JSON from S900 MSMAll inputs.

Required inputs:
  - Human.Brodmann09.32k_fs_LR.dlabel.nii (BALSA / WU-Minn HCP open-access data)
  - S900 MSMAll.L.midthickness.32k_fs_LR.surf.gii
  - S900 MSMAll.R.midthickness.32k_fs_LR.surf.gii

Install: python -m pip install nibabel numpy

The script deliberately does not download source data. Obtain the files from their
authoritative sources and comply with their access and redistribution terms.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import nibabel as nib
import numpy as np


def read_surface(path: Path):
    image = nib.load(str(path))
    if len(image.darrays) < 2:
        raise ValueError(f"{path} must contain coordinates and triangles")
    vertices = np.asarray(image.darrays[0].data, dtype=np.float32)
    faces = np.asarray(image.darrays[1].data, dtype=np.int32)
    if vertices.ndim != 2 or vertices.shape[1] != 3:
        raise ValueError(f"Unexpected vertex array in {path}: {vertices.shape}")
    if faces.ndim != 2 or faces.shape[1] != 3:
        raise ValueError(f"Unexpected triangle array in {path}: {faces.shape}")
    if faces.size and (faces.min() < 0 or faces.max() >= len(vertices)):
        raise ValueError(f"Triangle index out of range in {path}")
    return vertices, faces


def read_cifti_labels(path: Path, map_index: int):
    image = nib.load(str(path))
    axes = [image.header.get_axis(i) for i in range(len(image.shape))]
    label_dim = next((i for i, axis in enumerate(axes)
                      if isinstance(axis, nib.cifti2.cifti2_axes.LabelAxis)), None)
    brain_dim = next((i for i, axis in enumerate(axes)
                      if isinstance(axis, nib.cifti2.cifti2_axes.BrainModelAxis)), None)
    if label_dim is None or brain_dim is None:
        raise ValueError("Input must be a CIFTI dense-label file with LabelAxis and BrainModelAxis")
    label_axis, brain_axis = axes[label_dim], axes[brain_dim]
    if map_index < 0 or map_index >= image.shape[label_dim]:
        raise ValueError(f"Map index {map_index} is outside the label axis")
    data = np.asanyarray(image.dataobj)
    dense_values = np.take(data, map_index, axis=label_dim).reshape(-1).astype(np.int32)
    label_table = label_axis.label[map_index]
    result = {}
    for structure, section, subaxis in brain_axis.iter_structures():
        if structure not in ("CIFTI_STRUCTURE_CORTEX_LEFT", "CIFTI_STRUCTURE_CORTEX_RIGHT"):
            continue
        hemi = "left" if structure.endswith("LEFT") else "right"
        vertex_indices = np.asarray(subaxis.vertex, dtype=np.int32)
        result[hemi] = (vertex_indices, dense_values[section])
    return label_table, result


def area_meshes(vertices, faces, vertex_labels, label_table, hemisphere):
    output = []
    face_labels = vertex_labels[faces]
    for key, label_info in label_table.items():
        name = str(label_info[0])
        match = re.fullmatch(r"(\d+)_B05", name)
        if not match or int(key) == 0:
            continue
        number = int(match.group(1))
        # Assign a triangle only when at least two of its three vertices agree.
        # This avoids spreading labels across uncertain parcel boundaries.
        selected = (face_labels == int(key)).sum(axis=1) >= 2
        selected_faces = faces[selected]
        if not len(selected_faces):
            continue
        output.append({
            "id": f"ba-{number}-{hemisphere}",
            "brodmannNumber": number,
            "hemisphere": hemisphere,
            "sourceLabel": name,
            "triangleCount": int(len(selected_faces)),
            "indices": selected_faces.reshape(-1).astype(int).tolist(),
        })
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--labels", required=True, type=Path)
    parser.add_argument("--left-surface", required=True, type=Path)
    parser.add_argument("--right-surface", required=True, type=Path)
    parser.add_argument("--map-index", type=int, default=0)
    parser.add_argument("--output", type=Path, default=Path("assets/atlas/brodmann-s900.json"))
    parser.add_argument("--chunk-size", type=int, default=700_000,
                        help="Maximum characters per browser-loadable text chunk")
    args = parser.parse_args()
    if args.chunk_size < 1:
        parser.error("--chunk-size must be a positive integer")

    label_table, dense = read_cifti_labels(args.labels, args.map_index)
    hemispheres = []
    for hemi, surface_path in (("left", args.left_surface), ("right", args.right_surface)):
        vertices, faces = read_surface(surface_path)
        if hemi not in dense:
            raise ValueError(f"CIFTI file has no {hemi} cortical data")
        vertex_indices, values = dense[hemi]
        labels = np.zeros(len(vertices), dtype=np.int32)
        if len(vertex_indices) != len(values):
            raise ValueError(f"{hemi} vertex/label count mismatch")
        if vertex_indices.size and vertex_indices.max() >= len(vertices):
            raise ValueError(f"{hemi} CIFTI vertex index exceeds surface vertex count")
        labels[vertex_indices] = values
        areas = area_meshes(vertices, faces, labels, label_table, hemi)
        hemispheres.append({
            "hemisphere": hemi,
            "vertexCount": int(len(vertices)),
            "triangleCount": int(len(faces)),
            "positions": vertices.reshape(-1).round(4).tolist(),
            "areas": areas,
        })

    total = sum(len(h["areas"]) for h in hemispheres)
    if total == 0:
        raise ValueError("No Brodmann labels ending in _B05 were found; check the selected CIFTI map")
    payload = {
        "schemaVersion": 1,
        "atlas": "Brodmann areas projected to S900 MSMAll/fsLR 32k",
        "sourceLabelFile": args.labels.name,
        "coordinateSystem": "S900 MSMAll/fsLR surface coordinates in millimetres; Three.js adapter maps x,y,z to x,z,-y",
        "boundaryRule": "Triangles are assigned only when at least two vertices share the same atlas label",
        "hemispheres": hemispheres,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    serialized = json.dumps(payload, separators=(",", ":"))
    args.output.write_text(serialized, encoding="utf-8")
    for stale in args.output.parent.glob(f"{args.output.stem}.part-*.txt"):
        stale.unlink()
    for offset in range(0, len(serialized), args.chunk_size):
        part = offset // args.chunk_size + 1
        chunk_path = args.output.with_name(f"{args.output.stem}.part-{part:02d}.txt")
        chunk_path.write_text(serialized[offset:offset + args.chunk_size], encoding="utf-8")
    print(f"Wrote {args.output} and {part} browser-loadable chunks with {total} independently selectable parcels")
    for hemi in hemispheres:
        print(f"  {hemi['hemisphere']}: {len(hemi['areas'])} parcels, {hemi['vertexCount']} vertices")


if __name__ == "__main__":
    main()
