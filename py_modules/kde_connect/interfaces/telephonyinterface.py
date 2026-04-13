from __future__ import annotations

from sdbus import (
    DbusInterfaceCommonAsync,
    dbus_signal_async,
)


class OrgKdeKdeconnectDeviceTelephonyInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.telephony",
):
    @dbus_signal_async(
        signal_signature="sss",
        signal_args_names=("event", "number", "contactName"),
        signal_name="callReceived",
    )
    def call_received(self) -> tuple[str, str, str]:
        raise NotImplementedError
