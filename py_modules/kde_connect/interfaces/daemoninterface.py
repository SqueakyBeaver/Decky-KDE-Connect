from __future__ import annotations

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusPropertyEmitsChangeFlag,
    DbusUnprivilegedFlag,
    dbus_method_async,
    dbus_property_async,
    dbus_signal_async,
)


class OrgKdeKdeconnectDaemonInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.daemon",
):
    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="forceOnNetworkChange",
        result_args_names=(),
    )
    async def force_on_network_change(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        result_signature="s",
        flags=DbusUnprivilegedFlag,
        method_name="announcedName",
    )
    async def announced_name(
        self,
    ) -> str:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="s",
        flags=DbusUnprivilegedFlag,
        method_name="setAnnouncedName",
        result_args_names=(),
    )
    async def set_announced_name(
        self,
        name: str,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="bb",
        result_signature="as",
        flags=DbusUnprivilegedFlag,
        method_name="devices",
    )
    async def devices(
        self,
        only_reachable: bool = False,
        only_paired: bool = False,
    ) -> list[str]:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="bb",
        result_signature="a{ss}",
        flags=DbusUnprivilegedFlag,
        method_name="deviceNames",
    )
    async def device_names(
        self,
        only_reachable: bool = False,
        only_paired: bool = False,
    ) -> dict[str, str]:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="s",
        result_signature="s",
        flags=DbusUnprivilegedFlag,
        method_name="deviceIdByName",
    )
    async def device_id_by_name(
        self,
        name: str,
    ) -> str:
        raise NotImplementedError

    @dbus_method_async(
        result_signature="as",
        flags=DbusUnprivilegedFlag,
        method_name="linkProviders",
    )
    async def link_providers(
        self,
    ) -> list[str]:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="sb",
        flags=DbusUnprivilegedFlag,
        method_name="setLinkProviderState",
        result_args_names=(),
    )
    async def set_link_provider_state(
        self,
        link_provider: str,
        enabled: bool,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="ssss",
        flags=DbusUnprivilegedFlag,
        method_name="sendSimpleNotification",
        result_args_names=(),
    )
    async def send_simple_notification(
        self,
        event_id: str,
        title: str,
        text: str,
        icon_name: str,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        result_signature="s",
        flags=DbusUnprivilegedFlag,
        method_name="selfId",
    )
    async def self_id(
        self,
    ) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="as",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="pairingRequests",
    )
    def pairing_requests(self) -> list[str]:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="as",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="customDevices",
    )
    def custom_devices(self) -> list[str]:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="s",
        signal_args_names=("id",),
        signal_name="deviceAdded",
    )
    def device_added(self) -> str:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="s",
        signal_args_names=("id",),
        signal_name="deviceRemoved",
    )
    def device_removed(self) -> str:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="sb",
        signal_args_names=("id", "isVisible"),
        signal_name="deviceVisibilityChanged",
    )
    def device_visibility_changed(self) -> tuple[str, bool]:
        raise NotImplementedError

    @dbus_signal_async(
        signal_args_names=(),
        signal_name="deviceListChanged",
    )
    def device_list_changed(self) -> None:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="s",
        signal_args_names=("announcedName",),
        signal_name="announcedNameChanged",
    )
    def announced_name_changed(self) -> str:
        raise NotImplementedError

    @dbus_signal_async(
        signal_args_names=(),
        signal_name="pairingRequestsChanged",
    )
    def pairing_requests_changed(self) -> None:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="as",
        signal_args_names=("linkProviders",),
        signal_name="linkProvidersChanged",
    )
    def link_providers_changed(self) -> list[str]:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="as",
        signal_args_names=("customDevices",),
        signal_name="customDevicesChanged",
    )
    def custom_devices_changed(self) -> list[str]:
        raise NotImplementedError
