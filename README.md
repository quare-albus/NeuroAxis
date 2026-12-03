# NeuroAxis

An undergraduate-focused interactive learning environment for neuroanatomy and neurological localisation.

The long-term goal is to connect a 3D human body, neural pathways, cross-sectional anatomy, movement and gait, and lesion localisation. The project is being developed progressively, with anatomical accuracy taking priority over visual complexity.

## Current status

- [x] Project repository created
- [x] Initial static landing page
- [x] V1 scope documented
- [x] Interactive 3D neuroaxis viewer prototype (schematic geometry)
- [ ] Selectable anatomical structures
- [ ] Neural tract highlighting
- [ ] Cross-sectional navigation
- [ ] Gait animation
- [ ] Lesion and symptom localisation

## Development

The landing page and first 3D viewer prototype use plain HTML/CSS and Three.js ES modules loaded from jsDelivr. The current viewer uses explicitly schematic geometry to validate camera controls, touch interaction, selection and layer visibility. It is not an anatomically accurate model. The next step is to select and licence a suitable segmented GLB/glTF anatomy asset.

See [V1 Roadmap](docs/V1-ROADMAP.md) for stepwise milestones and acceptance criteria.

## Principles

1. Undergraduate-level usability.
2. Bidirectional learning: structure to function and findings to localisation.
3. Anatomical and physiological accuracy.
4. Mobile-first interaction, with desktop support.
5. Small, version-controlled, testable changes.

## Disclaimer

NeuroAxis is an educational project, not a diagnostic or clinical decision-support system.
