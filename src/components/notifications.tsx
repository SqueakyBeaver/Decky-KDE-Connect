import { useEffect, useState } from "react";
import { addEventListener, removeEventListener } from "@decky/api";
import { PanelSection, PanelSectionRow } from "@decky/ui";

export default function Notifications() {
  const [notifications, setNotifications] = useState<
    Array<KDEConnectNotification>
  >([]);

  function addNotification(notif: KDEConnectNotification) {
    setNotifications([...notifications, notif]);
  }
  function removeNotification(notif: KDEConnectNotification) {
    setNotifications(
      notifications.filter((n) => {
        if (n.device_id === notif.device_id) {
          return n.internal_id !== notif.internal_id;
        }
        return true;
      }),
    );
  }
  function updateNotification(notif: KDEConnectNotification) {
    setNotifications(
      notifications.map((n) => {
        if (
          n.device_id === notif.device_id &&
          n.internal_id === notif.internal_id
        )
          return notif;
        else return n;
      }),
    );
  }
  function clearAllNotifications(device_id: string) {
    setNotifications(notifications.filter((n) => n.device_id !== device_id));
  }

  useEffect(() => {
    addEventListener("notification_posted", addNotification);
    addEventListener("notification_removed", removeNotification);
    addEventListener("notification_updated", updateNotification);
    addEventListener("all_notifications_removed", clearAllNotifications);

    return () => {
      removeEventListener("notification_posted", addNotification);
      removeEventListener("notification_removed", removeNotification);
      removeEventListener("notification_updated", updateNotification);
      removeEventListener("all_notifications_removed", clearAllNotifications);
    };
  });

  return (
    <PanelSection title="Device Notifications">
      <PanelSectionRow>
        <header>h</header>
      </PanelSectionRow>
    </PanelSection>
  );
}
