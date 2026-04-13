from __future__ import annotations

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusPropertyEmitsChangeFlag,
    DbusUnprivilegedFlag,
    dbus_method_async,
    dbus_property_async,
    dbus_signal_async,
)


class OrgKdeKdeconnectDeviceClipboardInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.clipboard",
):
    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="sendClipboard",
        result_args_names=(),
    )
    async def send_clipboard(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="isAutoShareDisabled",
    )
    def is_auto_share_disabled(self) -> bool:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="b",
        signal_args_names=("b",),
        signal_name="autoShareDisabledChanged",
    )
    def auto_share_disabled_changed(self) -> bool:
        raise NotImplementedError
