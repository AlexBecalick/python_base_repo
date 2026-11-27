# python_base_repo

A small, tidy starting point for Python projects: `src/` layout, one place to
list dependencies, a reproducible environment, and automatic code checks.

```
src/my_project/   your package (importable code)
tests/            pytest tests
notebooks/        Jupyter notebooks (import from src/, don't copy code)
envs/             conda environment file
requirements/     lock file: exact versions of everything
scripts/          run_checks.sh, rename_project.py
pyproject.toml    name, dependencies, tool settings
```

## 1. Start a project

```bash
git clone <this-repo-url> my_analysis && cd my_analysis
python scripts/rename_project.py my_analysis   # renames my_project everywhere
```

Or click **Use this template** on GitHub. Then edit `description` in
`pyproject.toml` and this README.

## 2. Make the environment

**Conda** (easiest to work with):

```bash
conda env create -f envs/environment.yml
conda activate my-project
```

Or, use:

**uv** (faster, exact versions from the lock):

```bash
uv venv --python 3.12 .venv && source .venv/bin/activate
uv pip install -r requirements/requirements.lock
uv pip install -e . --no-deps
```

Either way your package is installed in editable mode: edits in `src/` apply
immediately, and `import my_project` works anywhere, notebooks included.

To use the env in Jupyter (e.g. JupyterLab on a server):

```bash
python -m ipykernel install --user --name my-project
```

## 3. Add a dependency

1. Add it to `dependencies` in `pyproject.toml`:
   ```toml
   dependencies = [
       "scanpy>=1.10",
   ]
   ```
   Tools you only need for development go under `dev` instead.
2. Install it:
   ```bash
   pip install -e ".[dev]"        # conda env
   uv pip install -e ".[dev]"     # uv env
   ```
3. Update the lock and commit both files:
   ```bash
   uv pip compile pyproject.toml --extra dev --universal -o requirements/requirements.lock
   ```

Only packages that pip cannot install (compilers, system libraries) go in
`envs/environment.yml`.

## 4. Coding practices

- Reusable code in `src/`, with type hints and a docstring; exploration in
  `notebooks/`.
- A test in `tests/` for anything you rely on.
- Data, results and secrets stay out of git (see `.gitignore`).
- Run the checks before committing:
  ```bash
  pre-commit install        # once per clone: ruff runs on every commit
  scripts/run_checks.sh     # ruff, format, mypy, pytest (same as CI)
  ruff check . --fix && ruff format .   # auto-fix most complaints
  ```
- Commit messages: `[feature]: add QC plots`, `[bugfix]: ...`, `[docs]: ...`.
- Note user-facing changes in `CHANGELOG.md`; release with
  `bump-my-version bump minor`.

## Licence

MIT, see [LICENSE](LICENSE).
