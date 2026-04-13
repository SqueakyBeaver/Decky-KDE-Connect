from __future__ import annotations

from typing import Any

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusUnprivilegedFlag,
    dbus_method_async,
    dbus_signal_async,
)


class OrgKdeKdeconnectDeviceSftpInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.sftp",
):
    @dbus_method_async(
        result_signature="b",
        flags=DbusUnprivilegedFlag,
        method_name="startBrowsing",
    )
    async def start_browsing(
        self,
    ) -> bool:
        raise NotImplementedError

    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="mount",
        result_args_names=(),
    )
    async def mount(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="unmount",
        result_args_names=(),
    )
    async def unmount(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        result_signature="b",
        flags=DbusUnprivilegedFlag,
        method_name="mountAndWait",
    )
    async def mount_and_wait(
        self,
    ) -> bool:
        raise NotImplementedError

    @dbus_method_async(
        result_signature="b",
        flags=DbusUnprivilegedFlag,
        method_name="isMounted",
    )
    async def is_mounted(
        self,
    ) -> bool:
        raise NotImplementedError

    @dbus_method_async(
        result_signature="s",
        flags=DbusUnprivilegedFlag,
        method_name="getMountError",
    )
    async def get_mount_error(
        self,
    ) -> str:
        raise NotImplementedError

    @dbus_method_async(
        result_signature="s",
        flags=DbusUnprivilegedFlag,
        method_name="mountPoint",
    )
    async def mount_point(
        self,
    ) -> str:
        raise NotImplementedError

    @dbus_method_async(
        result_signature="a{sv}",
        flags=DbusUnprivilegedFlag,
        method_name="getDirectories",
    )
    async def get_directories(
        self,
    ) -> dict[str, tuple[str, Any]]:
        raise NotImplementedError

    @dbus_signal_async(
        signal_args_names=(),
        signal_name="mounted",
    )
    def mounted(self) -> None:
        raise NotImplementedError

    @dbus_signal_async(
        signal_args_names=(),
        signal_name="unmounted",
    )
    def unmounted(self) -> None:
        raise NotImplementedError
