# Mama-Wix

Website of Innerlijke Kracht Coaching (Anne Simone Hoffman-Felix), hosted on Vercel at https://mama-wix.vercel.app.
Based on the Wix site https://annesimonehoffman.wixsite.com/nederlands.

| Dutch | English |
| --- | --- |
| `/` | `/en` |
| `/autisme` | `/en/autism` |
| `/inzichten` | `/en/insights` |

## Changing text, the email address or page titles

1. Edit `tools/content.py`. It holds every text in Dutch and English, and `EMAIL` and `SITE` at the top.
2. Run `pip install beautifulsoup4 fonttools brotli && python3 tools/build.py`.
3. Commit and push. Vercel puts it live automatically.

Do not edit `public/desktop` or `public/mobile` by hand: the build overwrites them.

| Path | What it is |
| --- | --- |
| `tools/base/` | Page designs taken from Wix, for computers and phones |
| `public/desktop/`, `public/mobile/` | Built pages. `vercel.json` sends phones to `mobile/` |
| `public/assets/` | Images, video, fonts, `site.js` and `site.css` |

Fonts: Encode Sans, Enriqueta, Nunito Sans and Libre Franklin (all SIL Open Font License).
