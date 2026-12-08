"""Puts the MA-Gym submodule on sys.path. Import before any manager_agent_gym import.
chdir is needed because MA-Gym's settings read .env from the working directory."""

import os
import sys

from .budget import ROOT

SUBMODULE = ROOT / "external" / "manager_agent_gym"
sys.path.insert(0, str(SUBMODULE))
os.chdir(SUBMODULE)
# the Agents SDK otherwise uploads a trace of every worker call
os.environ.setdefault("OPENAI_AGENTS_DISABLE_TRACING", "1")
