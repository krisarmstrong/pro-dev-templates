# Professional Development Template Suite (Python / Node.js / C++)

## Overview
This repository contains complete, production-grade starter templates for:

- **Python 3.x** projects (CLI, package, or service-based)
- **Node.js / React** web or tool projects
- **C / C++** applications using modern CMake workflows

Each project includes:
- Automated GitHub Actions CI/CD
- Code coverage reporting (Codecov)
- CodeQL security scanning
- Dependabot update support
- `.devcontainer/` for VS Code + optional Docker use
- Pre-commit hooks and linting configuration
- SPDX license headers
- Modern project structure and README scaffolding

---

## Repository Structure

```text
pro_dev_templates/
├── python/
│   ├── .github/
│   ├── .devcontainer/
│   ├── src/
│   ├── tests/
│   ├── pyproject.toml
│   ├── requirements.txt
│   └── README.md
├── node/
│   ├── .github/
│   ├── .devcontainer/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── README.md
└── cpp/
    ├── .github/
    ├── .devcontainer/
    ├── src/
    ├── include/
    ├── CMakeLists.txt
    └── README.md
```

---

## Usage Instructions

### General Setup
1. Extract the downloaded ZIP archive
2. Navigate to one of the language folders (`python/`, `node/`, `cpp/`)
3. Initialize Git:
   ```bash
   git init && git add . && git commit -m "Initial commit"
   gh repo create --source=. --public --push
   ```
4. Setup your Python/Node toolchain or C++ compiler as needed

### Python
- Create a virtualenv:
  ```bash
  python3 -m venv .venv && source .venv/bin/activate
  pip install -r requirements.txt
  ```
- Run tests:
  ```bash
  pytest --cov=src
  ```
- Format code:
  ```bash
  black src/ tests/
  flake8
  ```
- Version tagging:
  ```bash
  bumpver 1.0.0
  ```

### Node.js / React
- Install dependencies:
  ```bash
  npm install
  ```
- Start dev server:
  ```bash
  npm run dev
  ```
- Run tests + lint:
  ```bash
  npm test
  npx eslint src/
  ```

### C / C++
- Configure and build:
  ```bash
  cmake -S . -B build
  cmake --build build -j$(nproc)
  ```
- Run tests:
  ```bash
  ctest --test-dir build --output-on-failure
  ```
- Lint code:
  ```bash
  cppcheck --enable=all --inconclusive src/
  ```

---

## GitHub Actions CI/CD
- Push to `main` to trigger lint/test workflows
- Nightly build jobs run daily
- CodeQL security scans run weekly
- Codecov uploads test coverage reports automatically

---

## Optional Features
- **.devcontainer/**: Enable containerized development via VS Code Remote Containers
- **SPDX Headers**: Every file is properly licensed
- **Pre-commit**: Enforced code standards pre-push
- **Dependabot**: Auto-update workflows and packages weekly

---

## Requirements
- Python 3.8+
- Node.js 18+ / npm
- CMake 3.16+ and C++17 compiler
- `gh` CLI and GitHub account (for repo automation)

---

## Contributing
Each project includes contribution templates and best practices. Fork, edit, run pre-commit checks, and open a PR.

---

## License
Each template project includes an [SPDX MIT license header](https://spdx.org/licenses/MIT.html).

---

## Questions?
Use the `gh` CLI to open issues directly or connect via GitHub Discussions. These templates are ready for production or customization.

---

**Pro Dev Templates** — Modern, Secure, and Scalable by Design.