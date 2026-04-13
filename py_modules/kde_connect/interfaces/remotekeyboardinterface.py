from __future__ import annotations

from typing import Any

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusPropertyEmitsChangeFlag,
    DbusUnprivilegedFlag,
    dbus_method_async,
    dbus_property_async,
    dbus_signal_async,
)


class OrgKdeKdeconnectDeviceRemotekeyboardInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.remotekeyboard",
):
    @dbus_method_async(
        input_signature="sibbbb",
        flags=DbusUnprivilegedFlag,
        method_name="sendKeyPress",
        result_args_names=(),
    )
    async def send_key_press(
        self,
        key: str,
        special_key: int = 0,
        shift: bool = False,
        ctrl: bool = False,
        alt: bool = False,
        send_ack: bool = True,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="a{sv}b",
        flags=DbusUnprivilegedFlag,
        method_name="sendQKeyEvent",
        result_args_names=(),
    )
    async def send_qkey_event(
        self,
        key_event: dict[str, tuple[str, Any]],
        send_ack: bool = True,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="i",
        result_signature="i",
        flags=DbusUnprivilegedFlag,
        method_name="translateQtKey",
    )
    async def translate_qt_key(
        self,
        qt_key: int,
    ) -> int:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="remoteState",
    )
    def remote_state(self) -> bool:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="sibbb",
        signal_args_names=("key", "specialKey", "shift", "ctrl", "alt"),
        signal_name="keyPressReceived",
    )
    def key_press_received(self) -> tuple[str, int, bool, bool, bool]:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="b",
        signal_args_names=("state",),
        signal_name="remoteStateChanged",
    )
    def remote_state_changed(self) -> bool:
        raise NotImplementedError
