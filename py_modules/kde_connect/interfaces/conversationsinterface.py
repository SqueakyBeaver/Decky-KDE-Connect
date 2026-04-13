from __future__ import annotations

from typing import Any

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusUnprivilegedFlag,
    dbus_method_async,
    dbus_signal_async,
)


class OrgKdeKdeconnectDeviceConversationsInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.conversations",
):
    @dbus_method_async(
        result_signature="av",
        flags=DbusUnprivilegedFlag,
        method_name="activeConversations",
    )
    async def active_conversations(
        self,
    ) -> list[tuple[str, Any]]:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="xii",
        flags=DbusUnprivilegedFlag,
        method_name="requestConversation",
        result_args_names=(),
    )
    async def request_conversation(
        self,
        conversation_id: int,
        start: int,
        end: int,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="xsav",
        flags=DbusUnprivilegedFlag,
        method_name="replyToConversation",
        result_args_names=(),
    )
    async def reply_to_conversation(
        self,
        conversation_id: int,
        message: str,
        attachment_urls: list[tuple[str, Any]],
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="avsav",
        flags=DbusUnprivilegedFlag,
        method_name="sendWithoutConversation",
        result_args_names=(),
    )
    async def send_without_conversation(
        self,
        address_list: list[tuple[str, Any]],
        message: str,
        attachment_urls: list[tuple[str, Any]],
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="requestAllConversationThreads",
        result_args_names=(),
    )
    async def request_all_conversation_threads(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="xs",
        flags=DbusUnprivilegedFlag,
        method_name="requestAttachmentFile",
        result_args_names=(),
    )
    async def request_attachment_file(
        self,
        part_id: int,
        unique_identifier: str,
    ) -> None:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="v",
        signal_args_names=("msg",),
        signal_name="conversationCreated",
    )
    def conversation_created(self) -> tuple[str, Any]:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="x",
        signal_args_names=("conversationID",),
        signal_name="conversationRemoved",
    )
    def conversation_removed(self) -> int:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="v",
        signal_args_names=("msg",),
        signal_name="conversationUpdated",
    )
    def conversation_updated(self) -> tuple[str, Any]:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="xt",
        signal_args_names=("conversationID", "messageCount"),
        signal_name="conversationLoaded",
    )
    def conversation_loaded(self) -> tuple[int, int]:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="ss",
        signal_args_names=("filePath", "fileName"),
        signal_name="attachmentReceived",
    )
    def attachment_received(self) -> tuple[str, str]:
        raise NotImplementedError
