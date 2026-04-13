from __future__ import annotations

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusPropertyEmitsChangeFlag,
    DbusUnprivilegedFlag,
    dbus_method_async,
    dbus_property_async,
)


class OrgKdeKdeconnectDeviceMprisremoteInterface(
    DbusInterfaceCommonAsync,
    interface_name="org.kde.kdeconnect.device.mprisremote",
):
    @dbus_method_async(
        input_signature="i",
        flags=DbusUnprivilegedFlag,
        method_name="seek",
        result_args_names=(),
    )
    async def seek(
        self,
        offset: int,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        method_name="requestPlayerList",
        result_args_names=(),
    )
    async def request_player_list(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        input_signature="s",
        flags=DbusUnprivilegedFlag,
        method_name="sendAction",
        result_args_names=(),
    )
    async def send_action(
        self,
        action: str,
    ) -> None:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="i",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="volume",
    )
    def volume(self) -> int:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="i",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="length",
    )
    def length(self) -> int:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="isPlaying",
    )
    def is_playing(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="i",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="position",
    )
    def position(self) -> int:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="as",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="playerList",
    )
    def player_list(self) -> list[str]:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="player",
    )
    def player(self) -> str:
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
        property_name="artist",
    )
    def artist(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="album",
    )
    def album(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="localAlbumArtUrl",
    )
    def local_album_art_url(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
        property_name="canSeek",
    )
    def can_seek(self) -> bool:
        raise NotImplementedError
