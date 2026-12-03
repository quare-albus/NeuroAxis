# NeuroAxis — Anatomical asset review

**Status:** Preliminary candidate integration in the viewer; no model has been approved as final or anatomically validated.  
**Scope:** V1 M1.2 — selection of a licensed, independently selectable anatomical model for the neuroaxis.

## What NeuroAxis needs

The model must support more than a convincing full-body render. The important requirements are:

- Brain, brainstem and spinal cord represented with useful anatomical detail.
- Structures supplied as separate meshes or reliably separable mesh groups.
- Stable names or identifiers that can be mapped to NeuroAxis anatomical IDs.
- A format that can be converted to GLB/glTF and loaded by Three.js.
- Clear permission to modify, convert, optimise and redistribute the model in a public educational web app.
- Performance suitable for a mid-range mobile phone.

A model that looks complete but is one fused mesh is not sufficient for the planned selection, layer and tract features.

## Candidate review

| Candidate | What is established | Licence and redistribution | Main concern | Current assessment |
|---|---|---|---|---|
| **BodyParts3D (official LSDB archive)** | Official download page provides anatomical polygon meshes and IS-A / PART-OF structure tables. The listed mesh archives are 99% polygon-reduced OBJ sets. | The archive posted an official notice on 26 November 2026 confirming the currently effective licence for its download data is CC BY 4.0, despite older CC BY-SA 2.1 Japan comments in some OBJ headers. Attribution is still required. | Need to inspect CNS coverage, mesh naming, granularity, topology and whether the 99%-reduced meshes retain enough detail for teaching. OBJ assets need conversion and optimisation for web use. | **Useful comparison source.** The official archive offers separate mesh data, but CNS coverage and actual mesh usability remain to be tested. |
| **Z-Anatomy** | Open 3D anatomy atlas. Its model repository provides the human anatomy model in Blender and FBX formats; a third-party published pipeline reports conversion to segmented GLB files. | Z-Anatomy's repository states CC BY-SA 4.0 for its shared code and content. Its attribution file also identifies incorporated third-party components, including a University of Dundee inner-ear model under CC BY-NC-SA 4.0. | Share-alike obligations apply to derivatives. Embedded third-party assets require component-level review; the NC-SA component must not be redistributed in a way that exceeds its terms. Need to inspect the source model directly for useful neuroaxis segmentation. | **Strong technical comparison candidate**, but licensing and component provenance need careful handling. |
| **BodyParts3D 4.3 third-party downloader/dataset** | A third-party project reports 3,210 verified OBJ meshes and tools to select subsets. | Its repository distinguishes MIT-licensed downloader code from the downloaded anatomical data. The project documents the meshes as CC BY-SA 2.1 Japan. | Not the official archive distribution route; it uses undocumented viewer endpoints. Version and provenance should be independently checked before relying on it. | **Do not use as the initial source.** Prefer the official archive unless a specific missing structure justifies further investigation. |

## Sources

1. BodyParts3D official download page: https://dbarchive.biosciencedbc.jp/en/bodyparts3d/download.html
2. BodyParts3D official licence clarification (26 November 2026): https://dbarchive.biosciencedbc.jp/update_histories/180
3. Z-Anatomy model repository: https://github.com/Z-Anatomy/Models-of-human-anatomy
4. Z-Anatomy licence and attribution file: https://github.com/Z-Anatomy/Models-of-human-anatomy/blob/master/License.txt
5. Third-party BodyParts3D 4.3 downloader: https://github.com/olivercase/body_parts_3d_api
6. Third-party 4.3 dataset record: https://zenodo.org/records/22727173


## Additional check of the official structure catalogue

The official IS-A structure list confirms entries for the midbrain, pons, medulla oblongata, cerebellum, cranial nerve, optic tract, internal capsule and white matter of the neuraxis. It also contains many named cerebral structures. However, a search of the published English catalogue did not return an exact entry for **spinal cord** or **corticospinal tract**. This is a significant limitation for NeuroAxis: the catalogue is promising for selected brain and brainstem anatomy, but it cannot yet be assumed to provide the complete neuroaxis or the tract geometry we need.

Useful catalogue records include:
- Medulla oblongata — FMA62004 / BP5693.
- Midbrain — FMA61993 / BP5695.
- Pons — FMA67943 / BP6545.
- Cerebellum — FMA67944 / BP5696.
- Cranial nerve — FMA5865 / BP4693.
- Optic tract — FMA62046 / BP5706.
- Official IS-A list: https://dbarchive.biosciencedbc.jp/data/bodyparts3d/LATEST/isa_parts_list_e.txt

This is a catalogue-level check only. It does not prove that every listed structure has a usable mesh in the archive, nor does the absence of an exact English label prove that no related representation exists in another hierarchy. The actual OBJ archive and PART-OF relationships still need inspection.


## Additional candidate: web-ready Z-Anatomy-derived nervous-system GLB

A separate open-source project has exported a compact, segmented GLB from Z-Anatomy. This gives NeuroAxis a practical browser test without first requiring a local Blender conversion pipeline.

- **Asset:** `nervous.glb`
- **Published size:** 694,596 bytes (about 678 KiB)
- **Published triangle count:** 133,356
- **Published nervous-system structure groups:** 17
- **Format:** glTF 2.0 binary, Meshopt-compressed
- **Pinned upstream commit:** `53b679287cc618724a175063cb7e8ed0c9587f4d`
- **Asset path:** `frontend/web/public/anatomy/nervous.glb`
- **Manifest:** https://github.com/lucaspalharesbarbosa/astronaut-health-intelligence-platform/blob/master/frontend/web/public/anatomy/manifest.json
- **Asset licence:** CC BY-SA 4.0, as stated by the adapting project
- **Attribution:** Z-Anatomy; BodyParts3D; adaptation by Astronaut Health Intelligence Platform

The export includes brain, brainstem, cerebellum, deep cerebral structures, left and right cranial nerves, spinal cord, left and right spinal roots, upper/lower limb nerve groups and sympathetic/intercostal nerve groups. The source manifest describes each exported structure as a separately named mesh node.

**Known limitations from the source manifest and asset notes:**

- The brainstem is one grouped mesh; midbrain, pons and medulla are not independently selectable.
- Cranial nerves are grouped by side, not as individual nerves.
- Spinal cord and cauda equina are grouped; internal grey and white matter are not independently represented.
- Small brainstem nuclei, meninges and some other structures are excluded.
- This is a derivative, simplified reference model, not an expert-validated neuroanatomy teaching dataset.
- The adaptation project's source notes identify third-party upstream components. Review the complete asset licence and provenance before redistribution or any future commercial use.

**NeuroAxis implementation:** `viewer.html` now loads this GLB through a commit-pinned jsDelivr URL, uses Three.js GLTFLoader with MeshoptDecoder, assigns selectable categories to the named mesh nodes, and provides visibility and opacity controls. The binary has not been copied into the NeuroAxis repository. Live browser loading, CDN/CORS availability, selection accuracy and mobile performance remain unverified.

This is a **technical evaluation candidate only**, not the final NeuroAxis model decision.

## Preliminary recommendation

Use the **Z-Anatomy-derived nervous-system GLB** as the first browser integration test because it is already segmented and web-ready. Continue to compare it with the official BodyParts3D archive for anatomy coverage and licensing before final selection. The web-ready derivative is published under CC BY-SA 4.0 by its adapting project. This is workable for an open educational project only if NeuroAxis preserves attribution and shares any distributed derivative asset under compatible share-alike terms. The official BodyParts3D archive remains a separate candidate with its own current licence notice; the two sources must not be conflated.

This is a candidate recommendation, not final model approval. Do not add either model to the deployed app until the actual files have been inspected and the relevant licence and attribution records have been saved alongside the assets.

## Next validation tasks

- [ ] Download the official BodyParts3D IS-A and PART-OF mesh archives and structure tables.
- [ ] Identify the brain, cerebellum, brainstem, spinal cord, meninges and available cranial/peripheral nerve meshes.
- [ ] Check whether major subdivisions are independently selectable and whether names/IDs are stable.
- [ ] Inspect geometry quality, coordinate orientation, units, mesh count and file sizes.
- [x] Add a first GLB integration candidate to the Three.js viewer (live browser validation pending).
- [ ] Test loading time, memory use, selection and visibility on a mid-range phone.
- [ ] Compare the same neuroaxis subset against Z-Anatomy.
- [x] Record the candidate source, pinned upstream commit, attribution and stated licence; final provenance review remains pending.
- [ ] Obtain an anatomy review before treating the model as teaching-accurate.

## Decision gate

Choose a model only when it passes all four gates:

1. **Anatomy:** sufficient detail and correct structures for the V1 teaching scope.
2. **Segmentation:** separate selectable structures with a usable naming/ID system.
3. **Rights:** documented permission for modification, conversion, public hosting and redistribution.
4. **Performance:** acceptable loading and interaction on a mid-range mobile device.

Until the candidate passes the validation gates, treat the viewer as a prototype and the external GLB as an evaluation asset only.
