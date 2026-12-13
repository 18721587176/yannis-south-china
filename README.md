# Yannis Chen — South China

A static English-language website for licensed tour guide Yannis Chen, focused on four destinations:

- Shenzhen
- Guangzhou
- Gulongxia
- Foshan

The site follows the black, gold and warm-paper visual language of Yannis's original China website while narrowing the destination collection and adding a dedicated **Yannis & Her Travelers** section.

## Pages

- `index.html` — homepage
- `about.html` — guide profile and credentials
- `destinations.html` — four-destination collection
- `shenzhen.html`, `guangzhou.html`, `gulongxia.html`, `foshan.html` — destination routes
- `stories.html` — client feedback and photo archive
- `videos.html` — Instagram video embeds
- `policy.html` — links to official China entry resources
- `contact.html` — trip inquiry form
- `photo-credits.html` — image licensing information

## Editing Client Stories

The current story cards in `stories.html` are clearly marked layout placeholders. Before sharing the section publicly, replace:

1. The quote with the traveler's verified words.
2. The name with the traveler's name or agreed initials.
3. The country and travel year with accurate details.
4. The temporary destination image with an approved photo connected to that traveler.

Only publish client feedback and photographs with permission.

## Preview Locally

From the project folder:

```powershell
python -m http.server 8765
```

Then open `http://127.0.0.1:8765/`.

## Rebuilding

The repeated header and footer are generated from `scripts/build_site.py`.

```powershell
python scripts/build_site.py
```

Direct edits to generated HTML are also valid. If the shared header, footer or page shell changes, update the generator and rebuild.

## Contact Form

The form posts through FormSubmit to `kris52014@sina.com`. Its `_next` field currently assumes the GitHub Pages URL:

```text
https://18721587176.github.io/yannis-south-china/contact.html?sent=true
```

Update that URL if the final repository name changes.

## Image Credits

Selected Gulongxia and Foshan photographs are from Wikimedia Commons and are credited in `photo-credits.html`. Images reused from Yannis's original website remain part of the site's existing visual archive.

## GitHub Pages

Publish the repository as a public GitHub repository and configure GitHub Pages to deploy from the root of the default branch. The `.nojekyll` file is included for direct static hosting.
