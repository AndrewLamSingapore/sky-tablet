# Master artwork integration
The public player defaults to still artwork and preserves the existing film previews. Visitors can enable film motion; reduced-motion preferences prevent playback. The guided sequence, tablet pause, sound, interpretation and educational links remain available.

## Asset pack
Add four original WebP files at `assets/cinematic/master/gate.webp`, `gardens.webp`, `temple.webp`, `sky.webp`. The build validates all four together and injects their background paths only when the entire pack exists. The existing movie assets and original posters are untouched. Partial or invalid packs fail the build instead of shipping broken media. With no pack, existing published stills are retained.

The December 2, 2026 (Singapore) concept artwork was generated in ChatGPT and cropped from a four-panel illustration. The four scenes are artistic interpretations, not archaeological reconstructions or date-accurate astronomical images. Original model-specific details and usage rights should be recorded with the source pack; avoid implying historical accuracy.

## Verification
Run `npm run check`, then `npm run test:browser`. Inspect narrow portrait, landscape, reduced motion, still/film switching, tablet pause and direct scene navigation. Confirm production revision separately. The four master illustrations are included in the source release; deployment status must still be checked independently.

## Source integrity
The committed WebP files are the owner-approved ChatGPT-generated concept art, cropped from the four-panel illustration, with no claimed archaeological precision. Original provider/model internals are not recorded.

- `gardens.webp`: Git blob `2c1d556a718d2ba119f3ff967e1ac909f460e800`
- `gate.webp`: Git blob `023149c8a26f4daf65e57914de6644bbdf702c2c`
- `sky.webp`: Git blob `75274e26087933b98fe72ebfbf64c51121dfcf4e`
- `temple.webp`: Git blob `dac4f7230dc975842ad819423b2e1da66440bd9e`
