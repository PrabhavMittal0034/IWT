Name: Prabhav Mittal

## Website maintenance checklist
1. Update content (text, dates, images) and commit: `git commit -am "Update content"`.
2. Find broken links: `python check_links.py ../lab-39-40-debugging`
3. Validate HTML at https://validator.w3.org and CSS at https://jigsaw.w3.org/css-validator
4. Accessibility: every image has `alt`, forms have `label`, text contrast is readable, page works with keyboard only.
5. Responsive check at 360px, 768px and 1280px in DevTools.
6. Push changes (`git push`) and confirm GitHub Pages rebuilt the site.
