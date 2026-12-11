from kde_connect.modules import (
    BatteryModule,
    ClipboardModule,
    ConnectivityReportModule,
    ContactsModule,
    DaemonModule,
    DeviceFindMyPhoneModule,
    DeviceModule,
    DeviceNotificationsModule,
    DeviceSftpModule,
    KDEConnectModule,
    LockDeviceModule,
    MprisRemoteModule,
    NotificationModule,
    RemoteCommandsModule,
    RemoteControlModule,
    RemoteKeyboardModule,
    RemoteSystemVolumeModule,
    ShareModule,
    SmsModule,
    VirtualMonitorModule,
)

PLUGIN_MODULE_MAPPING: dict[str, type[KDEConnectModule]] = {
    "battery": BatteryModule,
    "clipboard": ClipboardModule,
    "connectivity_report": ConnectivityReportModule,
    "contacts": ContactsModule,
    "sms": SmsModule,
    "findmyphone": DeviceFindMyPhoneModule,
    "lockdevice": LockDeviceModule,
    "mprisremote": MprisRemoteModule,
    "notifications": DeviceNotificationsModule,
    "remotecommands": RemoteCommandsModule,
    "remotecontrol": RemoteControlModule,
    "remotekeyboard": RemoteKeyboardModule,
    "remotesystemvolume": RemoteSystemVolumeModule,
    "sftp": DeviceSftpModule,
    "share": ShareModule,
    "virtualmonitor": VirtualMonitorModule,
}


async def get_all_devices(onlyReachable: bool, onlyPaired: bool):
    return await DaemonModule().device_names(onlyReachable, onlyPaired)


class KDEConnectDevice(DeviceModule):
    battery: BatteryModule
    clipboard: ClipboardModule
    connectivity_report: ConnectivityReportModule
    contacts: ContactsModule
    findmyphone: DeviceFindMyPhoneModule
    lockdevice: LockDeviceModule
    mprisremote: MprisRemoteModule
    notifications: DeviceNotificationsModule
    remotecommands: RemoteCommandsModule
    remotecontrol: RemoteControlModule
    remotekeyboard: RemoteKeyboardModule
    remotesystemvolume: RemoteSystemVolumeModule
    sftp: DeviceSftpModule
    share: ShareModule
    sms: SmsModule
    virtualmonitor: VirtualMonitorModule

    def __init__(self, device_id: str):
        super().__init__(device_id)

    async def initialize_plugins(self):
        plugins = await self.plugins

        for i in plugins:
            if i in PLUGIN_MODULE_MAPPING:
                plugin_obj = PLUGIN_MODULE_MAPPING[i](self.id)
                await plugin_obj.initialize()
                setattr(self, i, plugin_obj)

    @property
    async def battery_level(self) -> int:
        return await BatteryModule(self.id).charge

    @property
    async def is_charging(self) -> bool:
        return await BatteryModule(self.id).is_charging

    @property
    async def notification_list(self) -> list[NotificationModule]:
        return [
            NotificationModule(self.id, notif_id)
            for notif_id in await self.notifications.active_notifications()
        ]

    @property
    async def plugins(self):
        return [i.removeprefix("kdeconnect_") for i in (await self.loaded_plugins())]

    def __repr__(self):
        return f"<KDE Connect Device id={self.id}>"


if __name__ == "__main__":

    async def main():
        for i in [
            "9fb8a57bfe364db18670ec0460d0f711",
            "14dad18dfc464f1a905ea76a1de332d0",
        ]:
            dev = KDEConnectDevice(i)
            await dev.initialize_plugins()

            print(await dev.name)
            print(await dev.is_plugin_enabled("kdeconnect_contacts"))
            print(await dev.plugins)

    import asyncio

    asyncio.run(main())
