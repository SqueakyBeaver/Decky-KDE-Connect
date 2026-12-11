from kde_connect.device import KDEConnectDevice
from kde_connect.modules import DaemonModule


async def get_pairable_devices():
    dev_ids = await DaemonModule().devices()

    devices = []

    for id in dev_ids:
        device = KDEConnectDevice(id)
        if not (await device.is_paired):
            devices.append(device)

    return devices



if __name__ == "__main__":
    async def main():
        d = await get_pairable_devices()

        print(d)

    import asyncio
    asyncio.run(main())
