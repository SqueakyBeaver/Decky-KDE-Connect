from kde_connect.interfaces import OrgKdeKdeconnectDaemonInterface
from kde_connect.modules import KDEConnectModule


class DaemonModule(KDEConnectModule, OrgKdeKdeconnectDaemonInterface):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)

        self._proxify(
            "org.kde.kdeconnect",
            "/modules/kdeconnect",
        )
