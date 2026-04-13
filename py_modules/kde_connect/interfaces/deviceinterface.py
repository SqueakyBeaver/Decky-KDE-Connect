from __future__ import annotations

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusPropertyEmitsChangeFlag,
    DbusUnprivilegedFlag,
    dbus_method_async,
    dbus_property_async,
    dbus_signal_async,
)


class OrgKdeKdeconnectDeviceInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device",
):
    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="requestPairing",
        result_args_names=(),
    )
    async def request_pairing(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="unpair",
        result_args_names=(),
    )
    async def unpair(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="reloadPlugins",
        result_args_names=(),
    )
    async def reload_plugins(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="acceptPairing",
        result_args_names=(),
    )
    async def accept_pairing(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="cancelPairing",
        result_args_names=(),
    )
    async def cancel_pairing(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="s",
        result_signature="s",
        flags=DbusUnprivilegedFlag,
        method_name="pluginIconName",
    )
    async def plugin_icon_name(
        self,
        plugin_name: str,
    ) -> str:
        raise NotImplementedError

    @dbus_method_async(
        result_signature="s",
        flags=DbusUnprivilegedFlag,
        method_name="encryptionInfo",
    )
    async def encryption_info(
        self,
    ) -> str:
        raise NotImplementedError

    @dbus_method_async(
        result_signature="i",
        flags=DbusUnprivilegedFlag,
        method_name="pairStateAsInt",
    )
    async def pair_state_as_int(
        self,
    ) -> int:
        raise NotImplementedError


    @dbus_method_async(
        result_signature="as",
        flags=DbusUnprivilegedFlag,
        method_name="loadedPlugins",
    )
    async def loaded_plugins(
        self,
    ) -> list[str]:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="s",
        result_signature="b",
        flags=DbusUnprivilegedFlag,
        method_name="hasPlugin",
    )
    async def has_plugin(
        self,
        name: str,
    ) -> bool:
        raise NotImplementedError

    @dbus_method_async(
        result_signature="s",
        flags=DbusUnprivilegedFlag,
        method_name="pluginsConfigFile",
    )
    async def plugins_config_file(
        self,
    ) -> str:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="sb",
        flags=DbusUnprivilegedFlag,
        method_name="setPluginEnabled",
        result_args_names=(),
    )
    async def set_plugin_enabled(
        self,
        plugin_name: str,
        enabled: bool,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="s",
        result_signature="b",
        flags=DbusUnprivilegedFlag,
        method_name="isPluginEnabled",
    )
    async def is_plugin_enabled(
        self,
        plugin_name: str,
    ) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="type",
    )
    def type(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="name",
    )
    def name(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="iconName",
    )
    def icon_name(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="verificationKey",
    )
    def verification_key(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="statusIconName",
    )
    def status_icon_name(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="isReachable",
    )
    def is_reachable(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="as",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="reachableAddresses",
    )
    def reachable_addresses(self) -> list[str]:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="as",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="activeProviderNames",
    )
    def active_provider_names(self) -> list[str]:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="isPaired",
    )
    def is_paired(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="isPairRequested",
    )
    def is_pair_requested(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="isPairRequestedByPeer",
    )
    def is_pair_requested_by_peer(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="i",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="pairState",
    )
    def pair_state(self) -> int:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="as",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="supportedPlugins",
    )
    def supported_plugins(self) -> list[str]:
        raise NotImplementedError

    @dbus_signal_async(
        signal_args_names=(),
        signal_name="pluginsChanged",
    )
    def plugins_changed(self) -> None:
        raise NotImplementedError

    @dbus_signal_async(
        signal_args_names=(),
        signal_name="linksChanged",
    )
    def links_changed(self) -> None:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="b",
        signal_args_names=("reachable",),
        signal_name="reachableChanged",
    )
    def reachable_changed(self) -> bool:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="i",
        signal_args_names=("pairState",),
        signal_name="pairStateChanged",
    )
    def pair_state_changed(self) -> int:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="s",
        signal_args_names=("error",),
        signal_name="pairingFailed",
    )
    def pairing_failed(self) -> str:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="s",
        signal_args_names=("name",),
        signal_name="nameChanged",
    )
    def name_changed(self) -> str:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="s",
        signal_args_names=("type",),
        signal_name="typeChanged",
    )
    def type_changed(self) -> str:
        raise NotImplementedError

    @dbus_signal_async(
        signal_args_names=(),
        signal_name="statusIconNameChanged",
    )
    def status_icon_name_changed(self) -> None:
        raise NotImplementedError
