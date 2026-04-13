from __future__ import annotations

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusUnprivilegedFlag,
    dbus_method_async,
)


class OrgKdeKdeconnectDeviceContactsInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.contacts",
):
    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="synchronizeRemoteWithLocal",
        result_args_names=(),
    )
    async def synchronize_remote_with_local(
        self,
    ) -> None:
        raise NotImplementedError
