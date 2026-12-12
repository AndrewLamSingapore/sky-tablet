[![THE SKY TABLET — From an ancient city to a sky full of questions.](docs/repository-banner.svg)](https://sky-tablet.vercel.app/)

# The Sky Tablet

**From an ancient city to a sky full of questions.**

[![An atmospheric interpretation of an ancient city beneath a star-filled sky](sky-atmosphere.webp)](https://sky-tablet.vercel.app/)

[**Enter the cinematic journey →**](https://sky-tablet.vercel.app/) · [**Connect with Andrew →**](https://authority-engine-app.vercel.app/contact?source=sky-tablet&intent=collaboration&utm_source=github&utm_medium=repository&utm_campaign=sky_tablet)

Begin at the city gate, pass through imagined terraces, encounter a modern interpretive tablet, and rise toward a stepped temple and the open sky. **MUL — “star”** introduces ancient sky vocabulary. Switch to touch-friendly scene exploration at any time.

A browser-based experiment by **Andrew Lam**, bringing together cultural history, interactive storytelling and technology. Select sound to hear the original generative score. No account required.

## Start here

| You want to… | Go to |
| --- | --- |
| Enter the experience | [Cinematic journey](https://sky-tablet.vercel.app/) and [public build notes](https://sky-tablet.vercel.app/notes.html) |
| Run or inspect the source | [Run and verify](#run-and-verify) and [Interpretation Lens architecture](docs/INTERPRETATION_LENS_ARCHITECTURE.md) |
| Read or contribute evidence | [Interpretation limits](#evidence-and-limits), [asset provenance](docs/2026-09-16-cinematic-repair.md) and [research discussions](https://github.com/AndrewLamSingapore/sky-tablet/discussions) · [Report a bug](https://github.com/AndrewLamSingapore/sky-tablet/issues) · [Wiki](https://github.com/AndrewLamSingapore/sky-tablet/wiki) |

[Browse the project and source directory](https://github.com/AndrewLamSingapore/AndrewLamSingapore#selected-work) · [About Andrew](https://authority-engine-app.vercel.app/about)

## What would you build from this?

A museum encounter? A learning experience? A different way to explain a difficult idea? Bring the question or the project you have in mind.

- [**Discuss a project with Andrew**](https://authority-engine-app.vercel.app/contact?source=sky-tablet&intent=collaboration&utm_source=github&utm_medium=repository)
- [**Share a research question or source**](https://authority-engine-app.vercel.app/contact?source=sky-tablet&intent=research&utm_source=github&utm_medium=repository)
- [**Stay connected on LinkedIn**](https://www.linkedin.com/in/lam-teck-sing-andrew-79886719)

If the experience interests you, **star this repository** to keep it within reach, or share the live link with someone who would enjoy exploring it.

## Current implementation

- **No WebGL requirement:** a cinematic HTML video and image player, with still-image fallbacks if video cannot play
- Image-led default with an explicit optional film-motion switch; short Ishtar Gate and Hanging Gardens film loops with their existing asset provenance; a high-resolution atmospheric temple and night-sky panorama
- A guided sequence that pauses at the modern tablet note until visitors explicitly continue
- Scene exploration using swipes, keyboard arrows and direct City, Temple and Wide sky shortcuts
- Responsive two-column controls and reserved space for the independent sound button on narrow phones
- Reduced-motion support, keyboard navigation, accessible modal reading and explicit historical interpretation boundaries
- An independent cinematic score, learning hub, public build notes and optional Buttondown signup (only when configured)
- Clear routes to Andrew, ORQEVIA, VELYQUA, The Portal and Living Worlds

The earlier procedural 3D implementation remains in Git history and historical build notes, not the active public player.

## Evidence and limits

Planet positions are illustrative, not a sky chart for a particular date. MUL labels sky vocabulary, not a named astronomical object.

The cinematic views are interpretive illustrations, not surveyed historical reconstructions or date-accurate astronomical simulations. Neither the depicted buildings nor the artistic film scenes are archaeological scans. Full photorealism is not claimed.

Browser tests exercise phone and desktop navigation, media fallback, interpretation routes and the tablet pause. They do not replace a final physical-device acceptance check. See the [historical 3D repair record](docs/2026-09-16-cinematic-repair.md) and [Interpretation Lens purpose and ownership](docs/INTERPRETATION_LENS_ARCHITECTURE.md).

## Run and verify

Run the build-backed local server, then open http://127.0.0.1:8765 in a modern browser. No WebGL or remote JavaScript CDN is required. `experience.html` and `cinematic-experience.js` own the scenes; `index.html` hosts the player and sound controls.

```bash
npm ci
npm run check
npm run test:browser
npm run serve
```

Install test browsers once with `npx playwright install --with-deps chromium webkit`. CI uses Node 24 and the committed dependency lock. Browser checks run on every pull request and main push.

Local checks and the static preview need only Node 24; Python is not required. The preview binds to `127.0.0.1`, serves only the generated `public` directory, and supports byte-range video seeking. Both local signup routes report email delivery disabled, even if a provider credential exists in the shell. Use the public notes locally; deployed signup needs the Vercel server function. The older Python documentation guard remains an optional CI compatibility check.

Email signup requires a server-only `BUTTONDOWN_API_KEY` environment variable in Vercel. Notes remain public at `/notes.html` and do not require an email address.

Current ORQEVIA source: [ORQEVIA-CURRENT-STATE.md](https://github.com/AndrewLamSingapore/orqevia/blob/main/ORQEVIA-CURRENT-STATE.md), reached through the portfolio pointer [STATUS.md](https://github.com/AndrewLamSingapore/orqevia/blob/main/STATUS.md). Each product owns its source, configuration, contracts and domain records. The [operational manifest](https://github.com/AndrewLamSingapore/orqevia/blob/main/governance/operational-manifest.json) is a dated historical reference. Source, CI, deployment and runtime acceptance are separate evidence.

Subscription routes share origin validation, an eight-second provider timeout and best-effort per-instance throttling (five requests per client in ten minutes). Distributed abuse protection requires a platform WAF rule. Missing credentials leave signup unavailable and display a notice; they do not count as a verified delivery integration.

## Campaign visual

Repository advertising creative, generated through the bounded Higgsfield
campaign (batch 2026-10-22, zero retries, under the US$0.03 cap):

[View the original Sky Tablet campaign visual (archived at the audited source revision)](https://github.com/AndrewLamSingapore/sky-tablet/blob/c9c01e717d8ad6810af122ede1c220225be73436/docs/ads/ad-1600x900.png). The original 1,419,235-byte PNG is preserved in Git history (blob `ff3a5905669bd6009040a599fee7fa6c742a47f8`); it is not required by the current educational or cinematic runtime.

## Cinematic experience standard

[Shared Authority cinematic design standard](https://github.com/AndrewLamSingapore/authority-engine/blob/main/docs/CINEMATIC-STANDARD.md) · [Cinematic showcase source](https://github.com/AndrewLamSingapore/authority-engine/blob/main/src/pages/CinematicShowcase.jsx).

The [cinematic release](https://github.com/AndrewLamSingapore/sky-tablet/pull/34) replaces the public WebGL scene with pre-rendered media, prepared viewpoints, still fallbacks and touch navigation. Use the [interpretive sky artwork](sky-atmosphere.webp) as a reference; richer city, tablet and temple key art remains an opportunity. Label all artistic interpretations separately from historical evidence. Physical-device acceptance is separate from source and deployment checks.

The player can adopt a four-image master pack atomically at build time. See [master artwork integration](docs/MASTER-ARTWORK.md). Until all four validated files are committed, the current original stills remain the default; no new artwork is claimed as published.
