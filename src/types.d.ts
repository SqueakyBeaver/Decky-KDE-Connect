declare module "*.svg" {
  const content: string;
  export default content;
}

declare module "*.png" {
  const content: string;
  export default content;
}

declare module "*.jpg" {
  const content: string;
  export default content;
}

interface KDEConnectNotification {
  device_id: string;
  internal_id: string;
  app_name: string;
  ticker: string;
  title: string;
  text: string;
  group_name: string;
  is_conversation: boolean;
  is_group_conversation: boolean;
  icon_path: string;
  dismissable: boolean;
  has_icon: boolean;
  silent: boolean;
  reply_id: string;
}
