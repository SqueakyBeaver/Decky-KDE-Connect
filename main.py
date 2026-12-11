import asyncio
import os

from kde_connect import KDEConnectDevice
from kde_connect.modules import DaemonModule

# The decky plugin module is located at decky-loader/plugin
# For easy intellisense checkout the decky-loader code repo
# and add the `decky-loader/plugin/imports` path to `python.analysis.extraPaths` in `.vscode/settings.json`
import decky

PROJECT_NAME = "decky-kdeconnect"


class Plugin:
    # A normal method. It can be called from the TypeScript side using @decky/api.
    async def add(self, left: int, right: int) -> int:
        return left + right

    async def long_running(self):
        await asyncio.sleep(15)
        # Passing through a bunch of random data, just as an example
        await decky.emit("timer_event", "Hello from the backend!", True, 2)

    # Asyncio-compatible long-running code, executed in a task when the plugin is loaded
    async def _main(self):
        self.loop = asyncio.get_event_loop()
        decky.logger.info("Hello World!")

    # Function called first during the unload process, utilize this to handle your plugin being stopped, but not
    # completely removed
    async def _unload(self):
        decky.logger.info("Goodnight World!")

    # Function called after `_unload` during uninstall, utilize this to clean up processes and other remnants of your
    # plugin that may remain on the system
    async def _uninstall(self):
        decky.logger.info("Goodbye World!")

    async def start_timer(self):
        self.loop.create_task(self.long_running())

    # Migrations that should be performed before entering `_main()`.
    async def _migration(self):
        decky.logger.info("Migrating")
        decky.migrate_logs(
            os.path.join(decky.DECKY_USER_HOME, ".config", PROJECT_NAME, "template.log")
        )
        decky.migrate_settings(
            os.path.join(decky.DECKY_HOME, "settings", "template.json"),
            os.path.join(decky.DECKY_USER_HOME, ".config", PROJECT_NAME),
        )
        decky.migrate_runtime(
            os.path.join(decky.DECKY_HOME, "template"),
            os.path.join(decky.DECKY_USER_HOME, ".local", "share", PROJECT_NAME),
        )

    async def get_devices(self, onlyReachable: bool = False, onlyPaired: bool = False):
        return await DaemonModule().device_names(onlyReachable, onlyPaired)

    async def get_device_info(self, device_id: str):
        device = KDEConnectDevice(device_id)
        await device.initialize_plugins()

        return await device.properties_get_all_dict() | {
            "id": device_id,
            "enabled_plugins": await device.loaded_plugins(),
            "battery_level": await device.battery_level,
            "is_charging": await device.is_charging,
            "active_notifications": 5
        }
