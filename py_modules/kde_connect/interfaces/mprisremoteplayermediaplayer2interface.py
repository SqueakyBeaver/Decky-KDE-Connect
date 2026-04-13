from __future__ import annotations

from sdbus import (
    DbusInterfaceCommonAsync,
    DbusPropertyEmitsChangeFlag,
    DbusUnprivilegedFlag,
    dbus_method_async,
    dbus_property_async,
)


class OrgMprisMediaPlayer2Interface(
    DbusInterfaceCommonAsync,
    interface_name="org.mpris.MediaPlayer2",
):
    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        result_args_names=(),
        method_name="raise",
    )
    async def _raise(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_method_async(
        flags=DbusUnprivilegedFlag,
        result_args_names=(),
    )
    async def quit(
        self,
    ) -> None:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def can_quit(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def can_raise(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="b",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def has_track_list(self) -> bool:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def desktop_entry(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="s",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def identity(self) -> str:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="as",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def supported_uri_schemes(self) -> list[str]:
        raise NotImplementedError

    @dbus_property_async(
        property_signature="as",
        flags=DbusPropertyEmitsChangeFlag,
    )
    def supported_mime_types(self) -> list[str]:
        raise NotImplementedError
