from kde_connect.interfaces import (
    OrgKdeKdeconnectDeviceNotificationsNotificationInterface,
)
from kde_connect.modules import KDEConnectModule


class NotificationModule(
    KDEConnectModule, OrgKdeKdeconnectDeviceNotificationsNotificationInterface
):
    """Module for getting info for a single notification"""

    def __init__(self, device_id: str, internal_id: str, *args, **kwargs):
        super().__init__(device_id, *args, **kwargs)

        self._proxify(
            "org.kde.kdeconnect",
            f"/modules/kdeconnect/devices/{device_id}/notifications/{internal_id}",
        )
