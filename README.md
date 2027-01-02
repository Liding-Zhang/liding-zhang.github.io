# My Academic Homepage

Welcome to my personal academic website!  

Here you can find:
- 📝 Research projects
- 📄 Publications
- 🎓 Academic background
- 📬 Contact information

This repository hosts the source code and content of my homepage.

## PDF downloads

The Pages workflow builds Jekyll on pushes to `main`, manual runs and
`academic-pdfs-ready` events. It downloads the approved English CV, Chinese CV
and publication list from a single revision and places them in `_site/files/`.
The three download URLs stay the same. Keep these PDFs out of Git.

Local Jekyll previews link to the live PDFs. To refresh a failed deployment,
run **Build and deploy the homepage** on `main` after resolving the error.
While Pages is configured to publish from a branch, this workflow only builds
the artifact. Set the Pages source to **GitHub Actions** to enable deployment.
