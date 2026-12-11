from kde_connect.interfaces import OrgKdeKdeconnectDeviceBatteryInterface
from kde_connect.modules import KDEConnectModule


class BatteryModule(KDEConnectModule, OrgKdeKdeconnectDeviceBatteryInterface):
    def __init__(self, device_id: str, *args, **kwargs):
        super().__init__(device_id, *args, **kwargs)

        self._proxify(
            "org.kde.kdeconnect",
            f"/modules/kdeconnect/devices/{device_id}/battery",
        )
