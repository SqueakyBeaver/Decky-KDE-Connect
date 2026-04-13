from kde_connect.interfaces import OrgKdeKdeconnectDeviceInterface


class DeviceModule(OrgKdeKdeconnectDeviceInterface):
    def __init__(self, device_id: str) -> None:
        super().__init__()

        self._proxify(
            "org.kde.kdeconnect",
            f"/modules/kdeconnect/devices/{device_id}",
        )
        self.id = device_id
