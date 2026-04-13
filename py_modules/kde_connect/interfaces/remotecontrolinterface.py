from __future__ import annotations

from typing import Any

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusUnprivilegedFlag,
    dbus_method_async,
)


class OrgKdeKdeconnectDeviceRemotecontrolInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.remotecontrol",
):
    @dbus_method_async(
        input_signature="(ii)",
        flags=DbusUnprivilegedFlag,
        method_name="moveCursor",
        result_args_names=(),
    )
    async def move_cursor(
        self,
        p: tuple[int, int],
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="a{sv}",
        flags=DbusUnprivilegedFlag,
        method_name="sendCommand",
        result_args_names=(),
    )
    async def send_command(
        self,
        body: dict[str, tuple[str, Any]],
    ) -> None:
        raise NotImplementedError
