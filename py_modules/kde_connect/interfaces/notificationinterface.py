from __future__ import annotations

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusPropertyEmitsChangeFlag,
    DbusUnprivilegedFlag,
    dbus_method_async,
    dbus_property_async,
    dbus_signal_async,
)


class OrgKdeKdeconnectDeviceNotificationsNotificationInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.notifications.notification",
):
    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="dismiss",
        result_args_names=(),
    )
    async def dismiss(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="reply",
        result_args_names=(),
    )
    async def reply(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="s",
        flags=DbusUnprivilegedFlag,
        method_name="sendReply",
        result_args_names=(),
    )
    async def send_reply(
        self,
        message: str,
    ) -> None:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="internalId",
    )
    def internal_id(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="appName",
    )
    def app_name(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="ticker",
    )
    def ticker(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="title",
    )
    def title(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="text",
    )
    def text(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="groupName",
    )
    def group_name(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="isConversation",
    )
    def is_conversation(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="isGroupConversation",
    )
    def is_group_conversation(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="iconPath",
    )
    def icon_path(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="dismissable",
    )
    def dismissable(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="hasIcon",
    )
    def has_icon(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="silent",
    )
    def silent(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="replyId",
    )
    def reply_id(self) -> str:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="s",
        signal_args_names=("m_internalId",),
        signal_name="dismissRequested",
    )
    def dismiss_requested(self) -> str:
        raise NotImplementedError

    @dbus_signal_async(
        signal_args_names=(),
        signal_name="replyRequested",
    )
    def reply_requested(self) -> None:
        raise NotImplementedError

    @dbus_signal_async(
        signal_args_names=(),
        signal_name="ready",
    )
    def ready(self) -> None:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="ss",
        signal_args_names=("key", "action"),
        signal_name="actionTriggered",
    )
    def action_triggered(self) -> tuple[str, str]:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="s",
        signal_args_names=("message",),
        signal_name="replied",
    )
    def replied(self) -> str:
        raise NotImplementedError
