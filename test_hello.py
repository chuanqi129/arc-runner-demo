"""Minimal test to verify ARC runner works."""

import os
import platform


def test_runner_environment():
    """Verify we're running on a Linux container (ARC runner pod)."""
    print(f"Python:   {platform.python_version()}")
    print(f"Platform: {platform.platform()}")
    print(f"Hostname: {platform.node()}")
    print(f"Runner:   {os.environ.get('RUNNER_NAME', 'N/A')}")
    print(f"Workflow: {os.environ.get('GITHUB_WORKFLOW', 'N/A')}")
    assert platform.system() == "Linux", "Expected Linux runner"


if __name__ == "__main__":
    test_runner_environment()
    print("\nAll checks passed!")
