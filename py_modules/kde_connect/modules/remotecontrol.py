from kde_connect.interfaces import OrgKdeKdeconnectDeviceRemotecontrolInterface
from kde_connect.modules import KDEConnectModule


class RemoteControlModule(
    KDEConnectModule, OrgKdeKdeconnectDeviceRemotecontrolInterface
):
    def __init__(self, device_id: str, *args, **kwargs) -> None:
        super().__init__(device_id, *args, **kwargs)

        self._proxify(
            "org.kde.kdeconnect",
            f"/modules/kdeconnect/devices/{device_id}/remotecontrol",
        )
