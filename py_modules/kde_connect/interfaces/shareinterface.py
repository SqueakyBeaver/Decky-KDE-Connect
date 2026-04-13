from __future__ import annotations

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusUnprivilegedFlag,
    dbus_method_async,
    dbus_signal_async,
)


class OrgKdeKdeconnectDeviceShareInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.share",
):
    @dbus_method_async(
        input_signature="s",
        flags=DbusUnprivilegedFlag,
        method_name="shareUrl",
        result_args_names=(),
    )
    async def share_url(
        self,
        url: str,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="as",
        flags=DbusUnprivilegedFlag,
        method_name="shareUrls",
        result_args_names=(),
    )
    async def share_urls(
        self,
        urls: list[str],
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="s",
        flags=DbusUnprivilegedFlag,
        method_name="shareText",
        result_args_names=(),
    )
    async def share_text(
        self,
        text: str,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="s",
        flags=DbusUnprivilegedFlag,
        method_name="openFile",
        result_args_names=(),
    )
    async def open_file(
        self,
        file: str,
    ) -> None:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="s",
        signal_args_names=("url",),
        signal_name="shareReceived",
    )
    def share_received(self) -> str:
        raise NotImplementedError
