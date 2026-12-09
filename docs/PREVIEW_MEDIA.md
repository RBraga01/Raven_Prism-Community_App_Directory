# Public app previews

The website displays optional, **author-sourced** previews from `docs/media.json`. This is a small, manually reviewed overlay for the 22 approved catalog entries; the canonical app list remains `data/apps.json`. The catalog's CSV, README table and Google Sheets sync do not contain or require image fields.

## Add a preview

1. Confirm the application is already in `data/apps.json`, with a publicly attributable source.
2. Select an actual screenshot, short animation or cover that the creator published in their public repository. Prefer screenshots of the application in use. A logo, illustration or project cover must **not** be labelled as a screenshot.
3. Link directly to the original GitHub blob and use its corresponding `raw.githubusercontent.com` image URL, without copying third-party media into this repository.
4. Add an entry keyed by the existing application `id` with `image_url`, `source_url`, factual `alt` and an honest `label` distinguishing **simulator capture**, **official example screenshot**, **developer animation** or **promotional artwork**.
5. Check reuse rights, creator attribution, image content, privacy, and load time. If an image appears to contain faces, personal data or copyrighted media that the author cannot license, leave that entry without a preview.
6. Run `python -m unittest discover -s tests -v` and `node --test tests/catalog-ui.test.mjs`, then review grid/list layouts on mobile and desktop. Honor creator takedown requests.

Images are fetched from the original public repositories using HTTPS with native lazy-loading. The site never executes a linked application or downloads third-party binaries. Unavailable/broken previews are hidden; the application listing and primary links remain usable. GitHub-hosted originals may change or disappear.

## Capturing a screenshot when none exists

Do not fabricate a screenshot, use AI-generated artwork in its place or claim hardware testing. If an author-published image is unavailable, the entry remains text-only until a real capture is reviewed.

For a reproducible capture:

1. Verify the app's public license and executable entry point. Do not copy Raven Framework proprietary code into the directory.
2. Run the application in a **sandboxed simulator**, using an isolated environment, no personal accounts, no production secrets, and synthetic inputs. Disable microphone, camera, network access and real-device connections unless essential and explicitly approved.
3. Capture the representative application state from the desktop simulator; remove window chrome only when the crop cannot imply a different device or operating environment.
4. Obtain the author's consent when needed before distributing media, retain original provenance, and identify the image as a **simulator screenshot**. A simulator image cannot substantiate physical-device compatibility.
5. Publish only approved images in a public, attributable source repository; add its link to `docs/media.json`.

A future isolated automation could take simulator captures for applications with known entry points. **Do not automatically run unknown third-party code in CI**, and never use an unsandboxed local computer for blind screenshot collection.

## Media format

```json
{
  "app-id-from-data-apps-json": {
    "image_url": "https://raw.githubusercontent.com/owner/repository/main/path/screenshot.png",
    "source_url": "https://github.com/owner/repository/blob/main/path/screenshot.png",
    "alt": "Factual accessible description of what is shown",
    "label": "Developer screenshot · simulator"
  }
}
```

Only reviewed GitHub-hosted PNG, JPEG, WebP or GIF URLs are supported. Label every capture by provenance, not by aspirational compatibility. The directory remains independent of Raven Resonance and does not imply official endorsement or safety certification.
