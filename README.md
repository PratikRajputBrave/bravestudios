# BRAVE Studios — V2 studio preview

Static HTML/CSS/JS with self-hosted GSAP and Lenis. Default warm cream/orange. Dark mode switches the supplied logo and persists locally. No backend. 

## Preview
Open index.html or run `python -m http.server 8000`. The separately delivered standalone HTML embeds the supplied artwork, logo, fonts and scripts. Internet is needed for YouTube playback, Instagram links and the original Frame Zero projects. All portfolio covers used here are local. No demo footage is included.

## Content
Edit data/projects.json and data/team.json. Regenerate js/fallback-data.js with `python update-fallback.py` for direct file-open previews. YouTube video titles were unavailable at build time; the generic titles can be replaced with confirmed titles. On HTTP(S), YouTube previews use a local thumbnail and load the official standard YouTube player only when clicked. Errors and load timeouts return to the local cover with an external watch link. Instagram opens the original post, not a simulated player. Photography covers use local gallery captures, with links to each project; the photographer should confirm permission to reuse imagery before publication.

## Deploy ONLY after approval
Create a new repository brave-studios. Upload the CONTENTS of this directory to the root of main, including .nojekyll. In Settings → Pages, choose Deploy from a branch → main → root. No GitHub repository was created or published. Do not replace existing repositories.

Portfolio media: six YouTube thumbnail previews and four Frame Zero gallery preview covers are bundled locally (WebP). Frame Zero covers are cropped gallery captures, not original high-resolution photographs. Video playback and original project links require internet access. A standalone preview opened as a local file links directly to YouTube; an HTTP(S)-hosted page attempts embedded playback. A direct Watch on YouTube link remains available even when playback is blocked.

Hero: a single cinematic studio composition combines a concert photograph, video-editing preview and Kuntal’s Pinterest creative portrait using real local portfolio images, with individually clickable projects and no automatic rotation.

Kuntal’s Royal Look — Orange Aesthetics cover uses a crop of her published Pinterest pin preview, linked to the original. Pinterest labels the original image AI-modified.

## Team and creator portfolios
Assign a unique stable `id` to each member in data/team.json. Set `leadership` to the public designation only for core leadership; all members automatically appear under Meet the BRAVE Ones. Each project lists one or more `creatorIds` matching these IDs, separate from its public credit. Category and creator filters combine; member profile and portfolio buttons select that creator. Regenerate fallback data after editing either JSON.
