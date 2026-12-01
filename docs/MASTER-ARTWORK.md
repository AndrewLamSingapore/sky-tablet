# Master artwork integration
The public player defaults to still artwork and preserves the existing film previews. Visitors can enable film motion; reduced-motion preferences prevent playback. The guided sequence, tablet pause, sound, interpretation and educational links remain available.

## Asset pack
Add four original WebP files at `assets/cinematic/master/gate.webp`, `gardens.webp`, `temple.webp`, `sky.webp`. The build validates all four together and injects their background paths only when the entire pack exists. The existing movie assets and original posters are untouched. Partial or invalid packs fail the build instead of shipping broken media. With no pack, existing published stills are retained.

The proposed December 2, 2026 (Singapore) concept artwork is generated in ChatGPT and cropped from a four-panel illustration. The four scenes are artistic interpretations, not archaeological reconstructions or date-accurate astronomical images. Original model-specific details and usage rights should be recorded with the source pack; avoid implying historical accuracy.

## Verification
Run `npm run check`, then `npm run test:browser`. Inspect narrow portrait, landscape, reduced motion, still/film switching, tablet pause and direct scene navigation. Confirm production revision separately. This document does not assert that an uncommitted image pack is live.
