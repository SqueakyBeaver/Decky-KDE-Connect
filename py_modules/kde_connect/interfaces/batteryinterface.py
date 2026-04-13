from __future__ import annotations

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusPropertyEmitsChangeFlag,
    dbus_property_async,
    dbus_signal_async,
)


class OrgKdeKdeconnectDeviceBatteryInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.battery",
):
    @dbus_property_async(
        property_signature="i",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="charge",
    )
    def charge(self) -> int:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="isCharging",
    )
    def is_charging(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="hasBattery",
    )
    def has_battery(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="iconName",
    )
    def icon_name(self) -> str:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="bi",
        signal_args_names=("isCharging", "charge"),
        signal_name="refreshed",
    )
    def refreshed(self) -> tuple[bool, int]:
        raise NotImplementedError
