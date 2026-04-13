from kde_connect.modules import BatteryModule, DaemonModule, DeviceModule


async def get_all_devices(onlyReachable: bool, onlyPaired: bool):
    return await DaemonModule().device_names(onlyReachable, onlyPaired)


class KDEConnectDevice(DeviceModule):
    def __init__(self, device_id: str):
        super().__init__(device_id)

    @property
    async def battery_level(self):
        return await BatteryModule(self.id).charge


if __name__ == "__main__":
    
    async def main():
        dev = KDEConnectDevice("9fb8a57bfe364db18670ec0460d0f711")
        
        print(await get_all_devices(False, False))
        print(await dev.name)
        print(await dev.battery_level)


    import asyncio
    asyncio.run(main())
    
