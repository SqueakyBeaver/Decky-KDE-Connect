from typing import override

from decky import emit
from kde_connect.interfaces import OrgKdeKdeconnectDeviceNotificationsInterface
from kde_connect.modules import KDEConnectModule, NotificationModule


class DeviceNotificationsModule(
    KDEConnectModule, OrgKdeKdeconnectDeviceNotificationsInterface
):
    """Module for getting a device's shared notification list"""

    def __init__(self, device_id: str, *args, **kwargs) -> None:
        super().__init__(device_id, *args, **kwargs)

        self._proxify(
            "org.kde.kdeconnect",
            f"/modules/kdeconnect/devices/{device_id}/devicenotifications",
        )

    @override
    async def initialize(self):
        async for id in self.notification_posted:
            await emit(
                "notification_posted",
                await NotificationModule(self.device_id, id).to_json(),
            )

        async for id in self.notification_removed:
            await emit(
                "notification_removed",
                await NotificationModule(self.device_id, id).to_json(),
            )

        async for id in self.notification_updated:
            await emit(
                "notification_updated",
                await NotificationModule(self.device_id, id).to_json(),
            )

        async for _ in self.all_notifications_removed:
            await emit("all_notifications_removed", self.device_id)
