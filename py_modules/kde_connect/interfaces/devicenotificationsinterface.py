from __future__ import annotations

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusUnprivilegedFlag,
    dbus_method_async,
    dbus_signal_async,
)


class OrgKdeKdeconnectDeviceNotificationsInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.notifications",
):
    @dbus_method_async(
        result_signature="as",
        flags=DbusUnprivilegedFlag,
        method_name="activeNotifications",
    )
    async def active_notifications(
        self,
    ) -> list[str]:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="ss",
        flags=DbusUnprivilegedFlag,
        method_name="sendReply",
        result_args_names=(),
    )
    async def send_reply(
        self,
        reply_id: str,
        message: str,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="ss",
        flags=DbusUnprivilegedFlag,
        method_name="sendAction",
        result_args_names=(),
    )
    async def send_action(
        self,
        key: str,
        action: str,
    ) -> None:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="s",
        signal_args_names=("publicId",),
        signal_name="notificationPosted",
    )
    def notification_posted(self) -> str:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="s",
        signal_args_names=("publicId",),
        signal_name="notificationRemoved",
    )
    def notification_removed(self) -> str:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="s",
        signal_args_names=("publicId",),
        signal_name="notificationUpdated",
    )
    def notification_updated(self) -> str:
        raise NotImplementedError

    @dbus_signal_async(
        signal_args_names=(),
        signal_name="allNotificationsRemoved",
    )
    def all_notifications_removed(self) -> None:
        raise NotImplementedError
