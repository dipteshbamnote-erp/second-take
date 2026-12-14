# Second Take

Expert feedback on MBA placement interview practice, in every vertical.

Static site: `index.html` is the whole app. Deployed on Vercel from the `main` branch.

## How this repo is organised
- The website files here (`index.html`, page `.html` files, `styles.css`, `data.js`, `app.js`) are the source. Vercel serves them as is.
- `api/progress.js` backs up each student's progress to a private Vercel Blob store, keyed by a hash of their recovery code. `api/health.js` checks the store can read and write.
- `tools/make-artifact.py OUT_DIR` builds the claude.ai version from these files.
