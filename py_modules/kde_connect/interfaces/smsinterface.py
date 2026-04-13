from __future__ import annotations

from typing import Any

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusUnprivilegedFlag,
    dbus_method_async,
)


class OrgKdeKdeconnectDeviceSmsInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.sms",
):
    @dbus_method_async(
        input_signature="avsavx",
        flags=DbusUnprivilegedFlag,
        method_name="sendSms",
        result_args_names=(),
    )
    async def send_sms(
        self,
        addresses: list[tuple[str, Any]],
        text_message: str,
        attachment_urls: list[tuple[str, Any]],
        sub_id: int = -1,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="requestAllConversations",
        result_args_names=(),
    )
    async def request_all_conversations(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="xxx",
        flags=DbusUnprivilegedFlag,
        method_name="requestConversation",
        result_args_names=(),
    )
    async def request_conversation(
        self,
        conversation_id: int,
        range_start_timestamp: int = -1,
        number_to_request: int = -1,
    ) -> None:
        raise NotImplementedError



    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="launchApp",
        result_args_names=(),
    )
    async def launch_app(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="xs",
        flags=DbusUnprivilegedFlag,
        method_name="requestAttachment",
        result_args_names=(),
    )
    async def request_attachment(
        self,
        part_id: int,
        unique_identifier: str,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="xs",
        flags=DbusUnprivilegedFlag,
        method_name="getAttachment",
        result_args_names=(),
    )
    async def get_attachment(
        self,
        part_id: int,
        unique_identifier: str,
    ) -> None:
        raise NotImplementedError
