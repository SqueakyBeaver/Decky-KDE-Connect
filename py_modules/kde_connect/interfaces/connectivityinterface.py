from __future__ import annotations

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusPropertyEmitsChangeFlag,
    dbus_property_async,
    dbus_signal_async,
)


class OrgKdeKdeconnectDeviceConnectivity_reportInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.connectivity_report",
):
    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="cellularNetworkType",
    )
    def cellular_network_type(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="i",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="cellularNetworkStrength",
    )
    def cellular_network_strength(self) -> int:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="iconName",
    )
    def icon_name(self) -> str:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="si",
        signal_args_names=("cellularNetworkType", "cellularNetworkStrength"),
        signal_name="refreshed",
    )
    def refreshed(self) -> tuple[str, int]:
        raise NotImplementedError
