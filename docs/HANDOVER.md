# NeuroAxis — Project handover

**Handover date:** 5 December 2026  
**Published application commit:** `699d838713039a662a5ac29fcfd64f7038804083` (development merged to main; subsequent publication fixes are recorded in branch history)  
**Working branch:** `development`  
**Repository:** https://github.com/quare-albus/NeuroAxis  
**Published/default branch:** `main`  
**Working branch:** `development` (kept in sync with the published HTML shell and viewer)

> This document is the working handover. Update it when a milestone, technical decision, blocker or failed approach changes. The live commit identifier is shown by the floating build tag on the landing page.

## 1. Project purpose

NeuroAxis is an undergraduate-focused interactive learning environment for neuroanatomy and neurological localisation. The long-term goal is bidirectional learning:

- Anatomy and lesion site → affected pathways, functions and expected findings.
- Clinical findings → possible neuroanatomical localisation.

The project prioritises anatomical accuracy, traceable sources, mobile usability and small version-controlled changes. It is an educational project, not a diagnostic or clinical decision-support tool.

## 2. Current repository and technical setup

- Plain HTML, CSS and JavaScript; no application framework or build step is currently required.
- Three.js ES modules provide the 3D scene, camera and interaction.
- `index.html` is the landing page.
- `viewer.html` contains the single-screen 3D viewer and its slide-in navigation drawer. `index.html` is a full-viewport shell that embeds the same viewer so the public landing route opens directly into the model.
- The viewer loads a GLB from a commit-pinned jsDelivr URL:
  `lucaspalharesbarbosa/astronaut-health-intelligence-platform/.../frontend/web/public/anatomy/nervous.glb`.
- The viewer uses GLTFLoader and MeshoptDecoder.
- The viewer occupies the full viewport; its complete options drawer slides in from the upper-left menu control, with in-drawer section navigation, an embedded V1 roadmap and no separate app route.
- The public page now scrolls vertically: the 3D viewer occupies the first viewport, followed by a seven-category clinical examination workspace (HMF, Speech, Visual, Sensory, Motor, CN and ANS) in one horizontally scrollable row. Selecting a category expands a larger examination panel; it is collapsed until a category is selected. Time course and working localisation remain available under a separate collapsed Additional case context disclosure. Existing local draft keys and copy/clear behaviour are retained, with a new HMF section added.
- The drawer now includes a Clinical localisation workspace derived from the project sketch: Time, Speech, Visual, Sensory, Motor, Cranial Nerves, ANS and Diagnosis. Each domain has three guided note fields. A draft is stored locally in the browser, can be restored after reload, copied as a summary, or cleared. Do not enter patient identifiers. This is documentation UX only; it does not calculate or validate localisation.
- Mobile regression review: the clinical workspace and its navigation anchor are present in the development source, but the user's screenshot still showed the previous menu without Clinical. The root cause was confirmed in the repository: `main`, the default branch, initially contained only `.gitignore`, `LICENSE` and `README.md`, while the application lived on `development` (97 commits ahead). The iframe cache key also did not match the current viewer revision, so the parent shell could keep loading an older viewer even after source updates. The full application was merged into `main`, and the current `index.html` and `viewer.html` were synchronised back to `development`. The iframe cache key now tracks the current viewer commit, and the version badge is static to avoid browser-side GitHub API pagination/CORS failures. The parent hamburger hides while the drawer is open. The menu button is fixed above the scene with a high stacking order for mobile visibility.
- The model background has been shifted from near-black navy to a lighter slate-blue gradient; the fog and lighting are brighter, and anatomy groups use a more differentiated warm/cool palette. A subsequent mobile review showed the deployed build still lacked a reliably visible menu and still used the older framing/background. The landing page now owns a fixed top-left menu button outside the iframe and forwards open/close state to the embedded viewer. The embedded viewer's own menu button is hidden to avoid duplication. The model camera fit multiplier was adjusted to 1.28 after the 1.12 setting cropped too much of the full body on mobile.
- Selection now keeps the selected structure in its anatomical group colour with a bright cyan outline/emissive accent, while fading other anatomy to 34% opacity. The selection panel exposes Fade others, Isolate, Hide selected and Restore all actions. The first highlight implementation over-emphasised the selected mesh with strong cyan emissive fill and transparent rendering of surrounding meshes. A subsequent screenshot showed detached cyan duplicate traces around branching anatomy. The scaled duplicate-outline mesh technique has now been removed entirely. Selection is applied directly to the original mesh material: a small colour lift and subtle emissive tint for the selected mesh, with other meshes kept opaque and dimmed. This avoids local-origin scaling artefacts and transparent sorting issues. Pointer selection now requires a short tap with less than 8 px movement; drags and multi-touch gestures no longer trigger accidental selection. Brodmann parcels use a brighter base surface and a clearer selected-parcel contrast.
- Selecting an individual GLB mesh illuminates that mesh at full opacity with a brighter cyan emissive highlight and makes the remaining anatomy translucent. Selecting a Brodmann parcel applies the same visual hierarchy to the selected parcel, using a brighter cyan highlight, and dims other parcels. A clear-highlight action resets both anatomy and atlas highlights.
- Brodmann atlas data is stored in eight text chunks under `assets/atlas/`; the viewer fetches all eight, concatenates them and parses the JSON.
- Project planning and technical notes are in `docs/`.

There is no verified automated test suite or deployment workflow documented at this handover. The GitHub Pages configuration endpoint was not available through the connected GitHub interface, and the live host could not be fetched from this environment. Both `main` and `development` now contain identical `index.html` and `viewer.html` blobs, so either branch-based Pages source receives the same shell/viewer implementation. Source-level verification is complete; live mobile browser verification remains pending.

## 3. What has been implemented

### Project foundation (M0)

- Repository and separate `development` and `main` branches exist.
- Responsive landing page and V1 roadmap exist.
- Three.js was selected for 3D rendering.
- Development continues on `development`; the current application is published on `main`. Merge reviewed development changes into `main` for publication, then sync any publication-only fixes back to `development`.

### 3D viewer (M1)

- Three.js scene, renderer, camera and orbit controls are implemented.
- Rotate/orbit, zoom, pan and reset-camera controls are present.
- Touch and desktop pointer interaction are supported in the viewer code.
- The current external GLB is loaded and its named mesh groups are assigned to selectable groups.
- Meshes are grouped into brain, brainstem, cerebellum, deep structures, cranial nerves, spinal cord, roots and peripheral nerve groups.
- Clicking a mesh selects it and displays a name and a short description.
- Group visibility and opacity controls are present.
- Loading progress and a model-load error state are present.
- The model is a candidate integration, not a final approved or anatomically validated asset.

### Brodmann area explorer (M1.4)

- Research/design decision: use a separate S900 MSMAll fsLR 32k cortical surface view. The nervous-system GLB is not registered to fsLR coordinates, so an overlay on that GLB was rejected as anatomically unjustified.
- A builder was adapted for the supplied BALSA/HCP source surface and Brodmann label data.
- The generated dataset contains 41 labelled parcels per hemisphere (82 total), independently selectable.
- Eight text chunks are committed as `assets/atlas/brodmann-s900.part-01.txt` through `part-08.txt`.
- The viewer loads the chunks, creates separate parcel meshes, supports search, left/right/both hemisphere selection and parcel highlighting, and switches between the neuroaxis model and cortical atlas.
- Structural checks are documented as passed: coordinate counts, parcel counts, index ranges, triangle triplets and reconstruction/parsing of all eight chunks.
- The applicable HCP/BALSA Open Access Data Use Terms were accepted by the project owner; required acknowledgement/citation must be retained when redistributing derived data.

### Landing page integration and transition

- The interactive viewer is embedded on the landing page itself in an iframe; it is not merely a static preview.
- The viewer expands into a focused full-screen overlay and can return to its original position.
- The transition uses approximately 650 ms CSS geometry/easing.
- The same iframe/model instance is retained during expansion and collapse, avoiding a deliberate model reload.
- The overlay can be closed using its close control or Escape.
- Latest known implementation commit before this handover: `baa525666e0e45afb9a4d3e1326c4a91d8fe43f8` — “Animate embedded viewer expansion and return geometry”.

## 4. Decisions and approaches tried

| Area | Approach tried / decision | Outcome |
|---|---|---|
| 3D stack | Three.js with plain HTML/CSS/JS | Retained; lightweight and compatible with current static hosting. |
| Initial anatomy | Schematic geometry | Useful to test camera, touch and selection; superseded for the current viewer and not acceptable as final anatomy. |
| Anatomical asset | External nervous-system GLB loaded from a commit-pinned CDN URL | Integrated as an evaluation candidate. Final licensing, provenance, anatomical completeness and browser reliability still need confirmation. |
| Mesh interaction | Use source mesh names to form selectable groups | Implemented, but grouping is coarse for some structures; individual nuclei/tracts are not independently represented. |
| Brodmann overlay | Overlay atlas labels on the current GLB | Rejected: no verified shared coordinate registration between the GLB and fsLR surface. |
| Brodmann surface | Separate S900 MSMAll fsLR 32k cortical surface | Selected; avoids pretending the two unrelated coordinate systems align. |
| Atlas file delivery | One large JSON upload | Too large/unwieldy for the Contents API workflow. |
| Atlas file delivery | Split generated JSON into eight ordered text chunks | Implemented; runtime concatenates the chunks before parsing. |
| Landing viewer | Navigate to a separate viewer page | Superseded for the primary flow; current goal is an embedded landing-page viewer with an animated expansion. |

### Earlier asset/data acquisition notes

- The project work included attempts to obtain and process BALSA/HCP source material, including the `BALSA_2016_lL_WG33.zip` archive.
- A prior download attempt reported `Fpnte69` as unavailable. Treat that as an acquisition/tooling issue from the earlier workflow, not proof that the final generated atlas is missing.
- The archive was subsequently obtained and used in the atlas-generation workflow, and the eight generated chunks are now present in the repository.
- If rebuilding the atlas, use the documented source files and builder instructions rather than repeating the earlier large-download workflow blindly.

## 5. Known limitations, failures and unverified behaviour

1. **Not yet browser-verified:** source inspection and structural checks do not establish that the deployed page works on real mobile and desktop browsers.
2. **GLB is not final-approved:** anatomy detail, mesh segmentation, provenance, redistribution rights and attribution require review. The external CDN dependency can fail or change availability even though the URL is commit-pinned.
3. **Coarse mesh grouping:** the current GLB groups many anatomical components together. It does not provide independently selectable individual cranial nerves, nuclei or all relevant structures.
4. **Brodmann visual validation pending:** successful JSON parsing does not prove correct orientation, camera framing, left/right convention, parcel boundaries or correspondence with the source atlas.
5. **Atlas limitations:** population-template surface; Brodmann boundaries are not universal sharp functional borders. It is a separate cortical view, not registered to the GLB.
6. **Mobile performance unknown:** the atlas is approximately 5.55 MB of JSON split across eight requests. Rendering, memory use and interaction performance on a mid-range phone need measurement.
7. **Transition needs real-device testing:** verify iframe resizing, touch interaction, viewport changes, browser chrome/safe areas, scroll locking and close behaviour. The current animation uses fixed timing and should be checked for reduced-motion accessibility.
8. **No confirmed CI/deployment automation:** no GitHub Actions workflow was found at the checked deployment workflow paths. Confirm repository Pages settings and deployment source.
9. **Version indicator runtime check pending:** the floating tag is implemented in `V1.xx.xx` format and derives the final number from the `development` branch commit count. Its GitHub API request and increment behaviour still need browser verification. It is a development build counter, not a formal semantic release tag.

## 6. Work remaining — prioritised

### Immediate: validate the current integrated experience

- [ ] Confirm the landing-page hamburger remains visible above the iframe and opens/closes the viewer drawer on mobile.
- [ ] Confirm the 1.28 camera fit gives a focused but complete body view on mobile.
- [ ] Confirm tapping highlights only the intended original mesh without detached duplicate traces; dragging and pinch gestures must not accidentally select anatomy.
- [ ] Confirm the lighter slate-blue background and revised anatomy palette improve visibility on a mid-range phone.

- [ ] Confirm the single-screen model fills the viewport on phone and desktop, with all options accessible from the slide-in menu and no navigation to separate app pages.
- [ ] Tap individual structures and Brodmann parcels; verify the selected anatomy is bright/full-opacity and all non-selected anatomy is translucent.
- [ ] Confirm the version label follows `V1.xx.xx` and increments after a new commit reaches `development`.
- [ ] Open the deployed development build on an Android phone and a desktop browser.
- [ ] Confirm the GLB loads; test orbit, zoom, pan, tap selection, visibility, opacity and reset.
- [ ] Confirm the landing page displays the actual interactive model without first navigating away.
- [ ] Test expand/collapse repeatedly, including Escape, close control, scrolling and viewport rotation/resizing.
- [ ] Confirm the iframe does not reload or lose the camera/selection state during the transition.
- [ ] Test the floating build tag and its link to the exact commit; test the fallback when GitHub API access fails.
- [ ] Record browser, device, console errors, load time and screenshots in an issue or this handover.

### M1.2: anatomy asset approval

- [ ] Complete source and licence review for the currently integrated GLB and all incorporated components.
- [ ] Record attribution and redistribution terms in the repository.
- [ ] Review mesh naming, anatomical completeness and independent selection with a neuroanatomy reviewer.
- [ ] Compare against official alternatives such as BodyParts3D and Z-Anatomy using the existing asset review.
- [ ] Decide whether to retain, replace or supplement the current GLB.

### M1.4: Brodmann atlas validation

- [ ] Verify all eight chunks load on the deployed site with no 404/CORS/parse errors.
- [ ] Check anterior/posterior, lateral/medial and inferior views.
- [ ] Confirm left/right/bilateral selection and direct parcel clicking.
- [ ] Compare labels and boundaries against the source atlas.
- [ ] Obtain expert review and document the atlas citation/acknowledgement.
- [ ] Measure mobile load time and memory; consider compression or a more efficient binary format if required.

### Complete the first usable V1

- [ ] Improve stable anatomical IDs and independent structure selection.
- [ ] Add highlight/isolate actions and reliable selection reset.
- [ ] Add standard anterior, posterior and lateral camera views.
- [ ] Implement the initial tract set: corticospinal, dorsal column–medial lemniscus, spinothalamic and spinocerebellar pathways.
- [ ] Add reviewed spinal cord and brainstem cross-sections linked to 3D levels.
- [ ] Add reference-backed structure/function and a small transparent lesion-localisation set.
- [ ] Add low-performance fallback and optimise model/atlas loading.
- [ ] Test accessibility, keyboard operation, reduced motion and mobile layouts.
- [ ] Review all included anatomy and content with a subject expert.
- [ ] Record third-party asset credits/licences and tag a formal V1 release.

### Later, not a blocker for first V1

- Rigged normal gait animation and gait-cycle controls.
- Abnormal gait library and biomechanical simulation.
- Exhaustive tract coverage and full clinical localisation engine.
- User accounts, cloud sync and progress analytics.

## 7. Recommended next action

Do not add another large feature yet. First run a focused validation pass on the live development build. Fix any load, orientation, interaction or transition issues found there. Then complete the anatomy/atlas reviews before expanding the tract and cross-section work.

## 8. Development and versioning rules

1. Work on `development`; keep `main` stable.
2. Make small, focused commits with descriptive messages.
3. After each meaningful commit, update this handover if status, decisions, blockers or next steps changed.
4. The floating tag displays `V1.0.xx`, using the live total commit count on `development` for the final numeric component. At the 73-commit checkpoint after the latest contrast and selection updates, the displayed value is `V1.0.73`; subsequent commits increment the live count automatically. It refreshes on page load, tab visibility and every five minutes; no version-file commit is required.
5. The short SHA is a live development build identifier, not a release version. Use Git tags such as `v1.0.0` only for reviewed releases.
6. Never mark an anatomical feature complete solely because it renders; require source and expert validation.
7. Do not merge to `main` until the applicable acceptance criteria pass.

## 9. Key project documents

- [README](../README.md)
- [V1 roadmap](V1-ROADMAP.md)
- [Anatomical asset review](ANATOMY-ASSET-REVIEW.md)
- [Brodmann area implementation](M1.4-BRODMANN-AREAS.md)
