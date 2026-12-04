Name: Prabhav Mittal

Errors found in `buggy.html` using the browser Developer Tools and the W3C validators, fixed in `index.html` / `style.css`:

| Error | Fix |
|-------|-----|
| `<html>` had no `lang`; no charset meta | Added `lang="en"` and `<meta charset="UTF-8">` |
| `<title>` not closed | Closed with `</title>` |
| Stylesheet `styles.css` returned 404 | Corrected to `style.css` |
| `colour` is not a CSS property | Changed to `color` |
| Missing `;` after `font-size: 30px` | Added semicolon |
| `width: 200px height: 100px` (missing `;`) | Added semicolon between declarations |
| `<h1>` closed with `</h2>` | Changed to `</h1>` |
| Image missing `alt`, file `logo.png` not found | Added `alt`, width/height and a valid source |
| `<p>` not closed | Added `</p>` |
| Broken link `aboutus.htm` | Pointed to `about.html` and created the page |
