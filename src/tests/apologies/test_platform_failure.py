# vim: set ft=python ts=4 sw=4 expandtab:

# Deliberate platform-specific failures, to prove that the ignore-runner-unavailable
# option still fails the build for real test failures.  Remove before merging.

import sys

import pytest


class TestPlatformFailure:
    @pytest.mark.skipif(sys.platform != "darwin", reason="MacOS only")
    def test_macos_failure(self):
        pytest.fail("Deliberate MacOS failure")

    @pytest.mark.skipif(sys.platform != "win32", reason="Windows only")
    def test_windows_failure(self):
        pytest.fail("Deliberate Windows failure")
