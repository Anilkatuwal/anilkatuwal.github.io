# Publish your engineering portfolio

1. Extract the ZIP. Keep index.html, style.css, site.js and assets together.
2. Sign in at https://github.com and create a public repository named YOUR-USERNAME.github.io (replace YOUR-USERNAME with your exact GitHub username).
3. In the repository choose Add file > Upload files. Upload the contents of the extracted folder, not the outer folder. Ensure index.html is at the repository root and assets is a folder. Commit changes.
4. Open Settings > Pages. Under Build and deployment choose Deploy from a branch, main, / (root), then Save.
5. Wait for the deployment. Open the URL shown in Settings > Pages: https://YOUR-USERNAME.github.io/.
6. Test all three 3D models, projection buttons, PDF download and mobile layout. Add the URL to your CV and LinkedIn.

The site is static and needs no API keys or build tools. Interactive GLB meshes are exported from the saved FreeCAD bodies; they are not editable parametric files. The 3D viewer uses Google's model-viewer CDN and needs internet access. Static projections remain available through the buttons. For local testing, run `python -m http.server 8000` in this folder and open http://localhost:8000. Do not rely on opening index.html directly for 3D loading.

Public content: your name, city, professional background, thesis and portfolio, LinkedIn and CAD meshes. Review before publishing. Private contact details, transcript and original editable CAD files are not included. Tutorial sources were not supplied; add attribution if known and confirm any tutorial reuse terms before publishing.
