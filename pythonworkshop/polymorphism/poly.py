class notification:

    def get_notification(self):
        pass

class Instagram(notification):
    def get_notification(self):
        print(f"notification for instagram")

class Facebook(notification):
    def get_notification(self):
        print(f"notification for Facebook")

instagram=Instagram()
Instagram.get_notification()s
