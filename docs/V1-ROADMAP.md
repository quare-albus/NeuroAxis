# NeuroAxis V1 — Stepwise development targets

## V1 objective

Deliver a usable undergraduate learning tool that lets a learner explore a 3D neuroaxis, select and highlight major structures and neural tracts, inspect relevant cross-sections, and understand basic structure–function relationships.

V1 should prioritise a reliable neuroanatomy experience. A comprehensive gait simulator and automated clinical localisation engine are later-stage goals, not prerequisites for the first release.

## Milestone 0 — Project foundation

**Target:** A stable, deployable project scaffold.

- [x] Create repository and development branch.
- [x] Add a mobile-friendly landing page.
- [x] Document the V1 scope.
- [x] Select the initial stack: plain HTML/CSS/JavaScript with Three.js for 3D rendering.
- [ ] Add a repeatable local development and deployment workflow.
- [ ] Establish model, code and content licensing records.

**Acceptance:** The landing page loads on mobile and desktop; changes can be tested on a separate development branch.

## Milestone 1 — 3D viewer

**Target:** Build the core 3D environment in which the learner can explore the neuroaxis. The viewer is one milestone within V1; its implementation tasks below are sub-points of M1.

### M1.1 — Rendering foundation
- [x] Select Three.js as the 3D rendering library.
- [x] Create the initial viewer and scene.
- [ ] Validate the GLB/glTF loading pipeline in live browsers and make it reusable for additional assets.

### M1.2 — Anatomical model

Candidate comparison and current GLB integration test: [Anatomical asset review](ANATOMY-ASSET-REVIEW.md). The current Z-Anatomy-derived nervous-system asset is a temporary evaluation candidate, not an approved final model.
- [x] Add temporary schematic geometry to test the viewer.
- [x] Identify and document candidate openly licensed human/neuroaxis models.
- [ ] Confirm that the evaluation model has suitable anatomical detail and independently selectable structures through live testing and expert review.
- [x] Replace schematic geometry with a first licensed GLB/glTF evaluation candidate (external, commit-pinned asset; final model selection pending).
- [ ] Record the model source, licence and attribution.

### M1.3 — Camera and navigation
- [x] Implement orbit/rotation.
- [x] Implement zoom.
- [x] Implement pan.
- [x] Implement reset-camera control.
- [x] Support touch gestures and desktop pointer controls.
- [ ] Add useful standard views (anterior, posterior and lateral).

### M1.4 — Structure interaction
- [x] Add basic click/tap selection to the prototype geometry.
- [x] Support click/tap selection on individual meshes in the current evaluation model.
- [x] Add independent visibility controls for model structure groups.
- [x] Highlight the selected mesh at full opacity and make non-selected anatomy translucent.
- [ ] Add a dedicated isolate action and stable IDs for all final-model structures.
- [x] Make surrounding anatomy translucent during selection; retain a global opacity control for manual adjustment.
- [x] Display the selected structure's name and concise description in the navigation drawer.

### M1.4 — Brodmann area explorer

Implementation review: [Brodmann area implementation](M1.4-BRODMANN-AREAS.md). The viewer adapter now targets the S900 MSMAll fsLR 32k cortical surface. The local build has generated 41 source parcels per hemisphere. The user has confirmed acceptance of the applicable HCP Open Access Data Use Terms; the generated JSON is still awaiting repository upload.
- [x] Review existing interactive atlas approaches and identify a human Brodmann reference atlas.
- [x] Add initial area search and independent catalogue selection.
- [x] Add left, right and bilateral hemisphere selection.
- [x] Select a same-coordinate-space S900 MSMAll/fsLR cortical surface approach instead of guessing an overlay on the current GLB.
- [x] Adapt the CIFTI/GIFTI-to-JSON builder to the supplied S900 surfaces and B05 label names.
- [x] Generate and structurally validate a local atlas asset: 41 parcels per hemisphere, 82 total.
- [x] Point the viewer adapter to the S900 atlas asset.
- [x] Confirm user acceptance of the applicable HCP/BALSA data-use terms and document the required attribution.
- [ ] Add the generated JSON asset to the repository under the same applicable terms.
- [ ] Test the generated atlas in a live browser and verify coordinate orientation.
- [ ] Validate parcel boundaries, hemispheres and views against the source atlas and expert review.

### M1.5 — Reliability and performance
- [x] Add initial loading and WebGL status messaging.
- [ ] Add robust model-load failure handling.
- [ ] Add a low-performance fallback.
- [ ] Optimise model size, texture size and rendering performance.
- [ ] Test on at least one mobile browser and one desktop browser.

**Acceptance:** A licensed anatomical model loads reliably. The learner can rotate, zoom, pan, reset, select structures and control visibility on a phone and desktop. The selected structure is bright and all other anatomy is translucent. The model fills the screen; options remain in a navigation drawer without opening separate pages. The viewer remains responsive on a mid-range phone. Schematic geometry is only a development placeholder and does not count as anatomical completion.

## Milestone 2 — Selectable anatomy and visual layers

**Target:** Clicking a structure changes what the learner sees.

- [ ] Use independently selectable meshes or mesh groups.
- [ ] Assign stable anatomical IDs to structures.
- [ ] Add highlight, isolate, hide/show and reset actions.
- [ ] Add opacity controls for surrounding anatomy.
- [ ] Display structure name, region and a concise description.
- [ ] Start with brain, brainstem, spinal cord and major peripheral structures.

**Acceptance:** Selecting one structure highlights the correct mesh without unintentionally selecting neighbouring structures. All controls work with touch.

## Milestone 3 — Major neural tract explorer

**Target:** Highlight anatomically meaningful pathways, not approximate decorative lines.

Initial tract set:
- [ ] Corticospinal tract.
- [ ] Dorsal column–medial lemniscus pathway.
- [ ] Spinothalamic pathway.
- [ ] Spinocerebellar pathways.
- [ ] Selected cranial nerve pathways where suitable assets and references are available.

For each pathway, record:
- [ ] Stable tract ID and name.
- [ ] Origin, course and termination.
- [ ] Laterality and decussation.
- [ ] Relevant anatomical landmarks and levels.
- [ ] Source references and review status.

**Acceptance:** A learner can select a tract, see its course, distinguish left and right, and inspect its crossings. Each pathway is checked against standard references before being marked verified.

## Milestone 4 — Cross-sectional anatomy

**Target:** Link the 3D location to an appropriate section.

- [ ] Add selected spinal cord cross-sections.
- [ ] Add selected brainstem sections.
- [ ] Label major structures and tracts.
- [ ] Link section level and orientation to the 3D viewer.
- [ ] Allow tract highlighting in both 3D and section views.

**Acceptance:** Selecting a supported level opens the matching section, with orientation and laterality clearly indicated.

## Milestone 5 — Basic functional learning

**Target:** Explain what a selected structure does and what a lesion may affect.

- [ ] Add concise function summaries for included structures.
- [x] Add a structured clinical profile workspace for time, speech, visual, sensory, motor, cranial nerve and autonomic findings, plus a clinician-entered working localisation field (data capture only; no inference).
- [ ] Add basic lesion-site selection for supported pathways.
- [ ] Show expected motor, sensory or cranial nerve effects.
- [ ] Explain laterality and findings above, at and below a lesion where relevant.
- [ ] Keep predictions rule-based, transparent and reference-backed.

**Acceptance:** A learner can explore a small, reviewed set of lesion examples and see why each predicted finding follows from the anatomy.

## Milestone 6 — Normal movement and gait preview

**Target:** Add movement without compromising the core anatomy viewer.

- [ ] Choose a rigged skeleton compatible with the selected body model.
- [ ] Add a normal walking animation.
- [ ] Add play, pause, speed and phase controls.
- [ ] Display the main gait-cycle phases.
- [ ] Validate joint motion and foot contact visually.

**Acceptance:** A normal gait cycle plays smoothly and can be paused and inspected. Abnormal gait patterns are not required for the first V1 release.

## Milestone 7 — V1 validation and release

- [ ] Review anatomical content with a suitable subject expert.
- [ ] Verify all included tract courses, crossings and section labels.
- [ ] Test mobile and desktop layouts.
- [ ] Test model loading, selection, highlighting and reset flows.
- [ ] Optimise model size and rendering performance.
- [ ] Add credits and licences for all third-party assets.
- [ ] Tag a versioned V1 release.

**V1 acceptance:** A learner can open the app, explore the neuroaxis, select structures, highlight the initial tract set, inspect supported cross-sections and learn basic structure–function relationships on a phone or desktop.

## Explicitly outside the first V1 scope

These are worthwhile extensions, but should not delay the first usable release:

- Full-body photorealistic muscle simulation.
- Large library of abnormal gait animations.
- Real-time biomechanical simulation.
- Exhaustive brain and spinal cord tract coverage.
- Automated localisation for every neurological presentation.
- User accounts, cloud synchronisation and progress analytics.

## Development rules

1. Build one working feature at a time.
2. Keep `main` stable; develop on `development` and merge tested milestones.
3. Do not add a 3D asset without recording its source and licence.
4. Do not mark anatomy as verified merely because it renders correctly.
5. Keep anatomical content separate from rendering and interface code.
6. Test touch interaction and performance throughout development.
