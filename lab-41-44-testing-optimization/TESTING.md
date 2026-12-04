Name: Prabhav Mittal

## Cross-browser / device testing
- [ ] Chrome, Firefox, Edge open the page without layout issues
- [ ] DevTools device toolbar: 360px, 768px, 1280px widths look correct
- [ ] No errors in the Console tab; no 404s in the Network tab

## Optimizations applied
- Images: `width`/`height` set (no layout shift), `loading="lazy"` for below-the-fold images, `fetchpriority="high"` for the main image
- CSS: minified (`style.min.css`), single file
- JavaScript: loaded with `defer`
- `preconnect` to the image host
- Check results in Lighthouse (DevTools > Lighthouse) before and after
