from __future__ import annotations

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusPropertyEmitsChangeFlag,
    DbusUnprivilegedFlag,
    dbus_method_async,
    dbus_property_async,
    dbus_signal_async,
)


class OrgKdeKdeconnectDeviceVirtualmonitorInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.virtualmonitor",
):
    @dbus_method_async(
        result_signature="b",
        flags=DbusUnprivilegedFlag,
        method_name="requestVirtualMonitor",
    )
    async def request_virtual_monitor(
        self,
    ) -> bool:
        raise NotImplementedError

    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="stop",
        result_args_names=(),
    )
    async def stop(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="lastError",
    )
    def last_error(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="isVirtualMonitorAvailable",
    )
    def is_virtual_monitor_available(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="active",
    )
    def active(self) -> bool:
        raise NotImplementedError

    @dbus_signal_async(
        signal_args_names=(),
        signal_name="activeChanged",
    )
    def active_changed(self) -> None:
        raise NotImplementedError
