# From Day 16 onwards, you will be creating your own PyCharm projects from scratch.
# Instead of using templates that I have created for you.
# It will be another step in your journey as a developer!
# But don't worry, I will explain how to do everything in the video tutorials on Udemy.
class User:
    def __init__(self,userId,username):
        self.Id = userId;
        self.username = username;
        self.following = 0;
        self.followers = 0;

    def follow(self,user):
        user.following += 1;
        self.followers += 1;


user_1 = User("001","Joe")
user_2 = User("002","leo")

user_1.follow(user_2)
print(user_1.following)
print(user_1.followers)
print(user_2.followers)
print(user_2.following)
