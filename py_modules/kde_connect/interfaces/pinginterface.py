from __future__ import annotations

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusUnprivilegedFlag,
    dbus_method_async,
)


class OrgKdeKdeconnectDevicePingInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.ping",
):
    @dbus_method_async(
        input_signature="s",
        flags=DbusUnprivilegedFlag,
        method_name="sendPing",
        result_args_names=(),
    )
    async def send_ping(
        self,
        custom_message: str | None = None,
    ) -> None:
        raise NotImplementedError
