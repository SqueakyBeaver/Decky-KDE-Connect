from __future__ import annotations

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusPropertyEmitsChangeFlag,
    DbusUnprivilegedFlag,
    dbus_method_async,
    dbus_property_async,
    dbus_signal_async,
)


class OrgKdeKdeconnectDeviceRemotecommandsInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.remotecommands",
):
    @dbus_method_async(
        input_signature="s",
        flags=DbusUnprivilegedFlag,
        method_name="triggerCommand",
        result_args_names=(),
    )
    async def trigger_command(
        self,
        key: str,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="editCommands",
        result_args_names=(),
    )
    async def edit_commands(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="ay",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="commands",
    )
    def commands(self) -> bytes:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="deviceId",
    )
    def device_id(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="canAddCommand",
    )
    def can_add_command(self) -> bool:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="ay",
        signal_args_names=("commands",),
        signal_name="commandsChanged",
    )
    def commands_changed(self) -> bytes:
        raise NotImplementedError
