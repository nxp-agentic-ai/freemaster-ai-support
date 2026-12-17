# Copyright 2026 NXP
#
# NXP Proprietary. This software is owned or controlled by NXP and may
# only be used strictly in accordance with the applicable license terms.
# By expressly accepting such terms or by downloading, installing,
# activating and/or otherwise using the software, you are agreeing that
# you have read, and that you agree to comply with and are bound by,
# such license terms.  If you do not agree to be bound by the applicable
# license terms, then you may not retain, install, activate or otherwise
# use the software.

"""FreeMASTER Lite install provider.

The installer (e.g. ``SW32_FreeMASTER_Lite_1.5.1_D2606.exe``) runs silently with
``-i silent`` and takes no response file.
"""

from __future__ import annotations

from nxp.mcp.shared.install import (
    BaseInstallAnywhereProvider,
    InstallDelivery,
    InstallMethod,
    InstallOffer,
)


class FreemasterProvider(BaseInstallAnywhereProvider):
    PROVIDER = "freemaster"
    DISPLAY_NAME = "FreeMASTER Lite"
    DOWNLOAD_URL = "https://www.nxp.com/design/design-center/software/development-software/freemaster-run-time-debugging-tool:FREEMASTER"
    NOTES = "Runs the FreeMASTER Lite installer silently (-i silent). Must be started from an elevated shell."
    ARTIFACT_PATTERNS = ("freemaster", "fmaster")
    REQUIRES_ELEVATION = True
    USES_PROPERTIES_FILE = False

    def offers(self) -> tuple[InstallOffer, ...]:
        return (
            InstallOffer(
                component=self.PROVIDER,
                provider=self.PROVIDER,
                method=InstallMethod.EXE_INSTALLER,
                delivery=InstallDelivery.STANDALONE,
                display_name=self.DISPLAY_NAME,
                supplies=frozenset({self.PROVIDER}),
                requires_installer_file=True,
                requires_elevation=self.REQUIRES_ELEVATION,
                download_url=self.DOWNLOAD_URL,
                notes=self.NOTES,
                rank=10,
                supported_options=self.supported_options,
            ),
        )
