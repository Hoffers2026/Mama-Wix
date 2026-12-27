# Mama-Wix

Static copy of https://annesimonehoffman.wixsite.com/nederlands, hosted on Vercel.
There is no build step: Vercel serves the `public/` folder.

| Path | What it is |
| --- | --- |
| `public/desktop/` | The three pages as shown on computers and tablets |
| `public/mobile/` | The same pages as shown on phones |
| `public/assets/` | Images, video, fonts, `site.js` (menu, fade-ins) and `site.css` |
| `vercel.json` | Sends phones to `mobile/` and everything else to `desktop/` |

A text change has to be made in both the `desktop` and the `mobile` file.

Pages: `/`, `/transformational`, `/copy-of-transformational-3`

The pages carry a `noindex` tag, like the original, so search engines skip them.
Remove `<meta content="noindex" name="robots"/>` from the six HTML files to change that.

Fonts: Encode Sans, Enriqueta, Nunito Sans and Libre Franklin (all SIL Open Font License).
