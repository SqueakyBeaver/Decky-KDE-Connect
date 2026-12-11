import json

from sdbus import DbusInterfaceCommonAsync


class KDEConnectModule(DbusInterfaceCommonAsync):
    def __init__(self, device_id: str = "", *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.device_id = device_id

    async def initialize(self) -> None:
        return

    async def to_json(self):
        return json.dumps(
            {"device_id": self.device_id} | await self.properties_get_all_dict("ignore")
        )


from .battery import BatteryModule
from .clipboard import ClipboardModule
from .connectivity_report import ConnectivityReportModule
from .contacts import ContactsModule
from .conversations import ConversationsModule
from .daemon import DaemonModule
from .device import DeviceModule
from .findmyphone import DeviceFindMyPhoneModule
from .lockdevice import LockDeviceModule
from .mprisremote import MprisRemoteModule
from .notification import NotificationModule
from .notifications import DeviceNotificationsModule
from .remotecommands import RemoteCommandsModule
from .remotecontrol import RemoteControlModule
from .remotekeyboard import RemoteKeyboardModule
from .remotesystemvolume import RemoteSystemVolumeModule
from .sftp import DeviceSftpModule
from .share import ShareModule
from .sms import SmsModule
from .virtualmonitor import VirtualMonitorModule

__all__ = [
    "BatteryModule",
    "ClipboardModule",
    "ConnectivityReportModule",
    "ContactsModule",
    "ConversationsModule",
    "DaemonModule",
    "DeviceFindMyPhoneModule",
    "DeviceModule",
    "DeviceNotificationsModule",
    "DeviceSftpModule",
    "KDEConnectModule",
    "LockDeviceModule",
    "MprisRemoteModule",
    "NotificationModule",
    "RemoteCommandsModule",
    "RemoteControlModule",
    "RemoteKeyboardModule",
    "RemoteSystemVolumeModule",
    "ShareModule",
    "SmsModule",
    "VirtualMonitorModule",
]
