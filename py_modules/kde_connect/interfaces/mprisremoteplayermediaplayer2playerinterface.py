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


class OrgMprisMediaPlayer2PlayerInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.mpris.MediaPlayer2.Player",
):
    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        result_args_names=(),
    )
    async def next(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        result_args_names=(),
    )
    async def previous(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        result_args_names=(),
    )
    async def pause(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        result_args_names=(),
    )
    async def play_pause(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        result_args_names=(),
    )
    async def stop(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        result_args_names=(),
    )
    async def play(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="x",
        flags=DbusUnprivilegedFlag,
        result_args_names=(),
    )
    async def seek(
        self,
        offset: int,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="ox",
        flags=DbusUnprivilegedFlag,
        result_args_names=(),
    )
    async def set_position(
        self,
        track_id: str,
        position: int,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="s",
        flags=DbusUnprivilegedFlag,
        result_args_names=(),
    )
    async def open_uri(
        self,
        uri: str,
    ) -> None:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def playback_status(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="d",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def rate(self) -> float:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="a{sv}",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def metadata(self) -> dict[str, tuple[str, Any]]:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="d",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def volume(self) -> float:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="x",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def position(self) -> int:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="d",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def minimum_rate(self) -> float:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="d",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def maximum_rate(self) -> float:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def can_go_next(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def can_go_previous(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def can_play(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def can_pause(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def can_seek(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def can_control(self) -> bool:
        raise NotImplementedError

    @dbus_signal_async(
        signal_signature="x",
        signal_args_names=("position",),
    )
    def seeked(self) -> int:
        raise NotImplementedError
