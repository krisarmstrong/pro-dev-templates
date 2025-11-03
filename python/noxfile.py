# SPDX-License-Identifier: MIT
import nox

@nox.session(python=["3.8", "3.9", "3.10"])
def tests(session):
    session.install("pytest", "coverage")
    session.run("pytest")

@nox.session
def lint(session):
    session.install("black", "flake8", "isort")
    session.run("black", "--check", ".")
    session.run("isort", "--check-only", ".")
    session.run("flake8", "src")

@nox.session
def format(session):
    session.install("black", "isort")
    session.run("black", ".")
    session.run("isort", ".")
