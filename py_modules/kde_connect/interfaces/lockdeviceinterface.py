from __future__ import annotations

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusPropertyEmitsChangeFlag,
    DbusUnprivilegedFlag,
    dbus_method_async,
    dbus_property_async,
    dbus_signal_async,
)


class OrgKdeKdeconnectDeviceLockdeviceInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.lockdevice",
):
    @dbus_method_async(
        input_signature="b",
        flags=DbusUnprivilegedFlag,
        method_name="setLocked",
        result_args_names=(),
    )
    async def set_locked(
        self,
        arg_0: bool,
    ) -> None:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="isLocked",
    )
    def is_locked(self) -> bool:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="b",
        signal_args_names=("locked",),
        signal_name="lockedChanged",
    )
    def locked_changed(self) -> bool:
        raise NotImplementedError
