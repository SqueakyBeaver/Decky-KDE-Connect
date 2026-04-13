from __future__ import annotations

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusUnprivilegedFlag,
    dbus_method_async,
)


class OrgKdeKdeconnectDeviceFindmyphoneInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.findmyphone",
):
    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="ring",
        result_args_names=(),
    )
    async def ring(
        self,
    ) -> None:
        raise NotImplementedError
