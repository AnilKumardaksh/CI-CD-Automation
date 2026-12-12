# CI/CD Automation Project

A beginner-friendly static website project demonstrating Continuous Integration and Continuous Deployment with GitHub Actions and GitHub Pages.

## Pipeline

1. Push code to `main` or open a pull request targeting `main`.
2. GitHub Actions installs the Python test dependency and runs `pytest`.
3. On a successful push to `main`, the workflow publishes the `site/` folder to GitHub Pages.

## Project structure

```text
.github/workflows/ci-cd.yml   # CI/CD workflow
site/                         # Static website published to Pages
tests/                        # Automated tests
requirements.txt              # Python test dependency
```

## Run tests locally

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

## Enable GitHub Pages

After pushing this repository to GitHub:

1. Open **Settings → Pages**.
2. Under **Build and deployment → Source**, select **GitHub Actions**.
3. Open the **Actions** tab and watch the `CI-CD Pipeline` workflow.
4. After the deploy job succeeds, open the Pages URL shown in the workflow or in **Settings → Pages**.

The website is static HTML/CSS/JavaScript. GitHub Pages does not run a Python or Java backend.
