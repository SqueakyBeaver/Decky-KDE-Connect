from kde_connect.interfaces import OrgKdeKdeconnectDeviceRemotecontrolInterface


class RemoteControlModule(OrgKdeKdeconnectDeviceRemotecontrolInterface):
    def __init__(self, device_id: str) -> None:
        super().__init__()

        self._proxify(
            "org.kde.kdeconnect",
            f"/modules/kdeconnect/devices/{device_id}/remotecontrol",
        )
