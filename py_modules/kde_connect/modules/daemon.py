from kde_connect.interfaces import OrgKdeKdeconnectDaemonInterface


class DaemonModule(OrgKdeKdeconnectDaemonInterface):
    def __init__(self) -> None:
        super().__init__()

        self._proxify(
            "org.kde.kdeconnect",
            "/modules/kdeconnect",
        )
