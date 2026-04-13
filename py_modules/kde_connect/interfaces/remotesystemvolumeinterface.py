from __future__ import annotations

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusPropertyEmitsChangeFlag,
    DbusUnprivilegedFlag,
    dbus_method_async,
    dbus_property_async,
    dbus_signal_async,
)


class OrgKdeKdeconnectDeviceRemotesystemvolumeInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.remotesystemvolume",
):
    @dbus_method_async(
        input_signature="si",
        flags=DbusUnprivilegedFlag,
        method_name="sendVolume",
        result_args_names=(),
    )
    async def send_volume(
        self,
        name: str,
        volume: int,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="sb",
        flags=DbusUnprivilegedFlag,
        method_name="sendMuted",
        result_args_names=(),
    )
    async def send_muted(
        self,
        name: str,
        muted: bool,
    ) -> None:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="ay",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="sinks",
    )
    def sinks(self) -> bytes:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="deviceId",
    )
    def device_id(self) -> str:
        raise NotImplementedError

    @dbus_signal_async(
        signal_args_names=(),
        signal_name="sinksChanged",
    )
    def sinks_changed(self) -> None:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="si",
        signal_args_names=("name", "volume"),
        signal_name="volumeChanged",
    )
    def volume_changed(self) -> tuple[str, int]:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="sb",
        signal_args_names=("name", "muted"),
        signal_name="mutedChanged",
    )
    def muted_changed(self) -> tuple[str, bool]:
        raise NotImplementedError
