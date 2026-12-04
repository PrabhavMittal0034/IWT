Name: Prabhav Mittal

# Deploy a static website on GitHub Pages

1. Create a GitHub account and click **New repository** (e.g. `my-website`), set it to **Public**.
2. On your computer, put the site files (`index.html`, `style.css`, ...) in one folder. `index.html` must be in the root.
3. Upload the files:
   - Web: **Add file > Upload files > Commit changes**, or
   - Git:
     ```
     git init
     git add .
     git commit -m "Initial commit"
     git branch -M main
     git remote add origin https://github.com/<username>/my-website.git
     git push -u origin main
     ```
4. In the repository open **Settings > Pages**.
5. Under **Build and deployment** choose **Deploy from a branch**, select **main** and **/ (root)**, then **Save**.
6. After 1-2 minutes the site is live at `https://<username>.github.io/my-website/`.
7. Verify: open the link, test on mobile width, and check for broken links.
