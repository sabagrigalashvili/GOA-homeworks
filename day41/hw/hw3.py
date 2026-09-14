def log_user_activity(username, action):
    file = open("activity.log", "a")
    file.write(f"User: {username}, Action: {action}\n")
    file.close()


log_user_activity("Saba", "Login")
log_user_activity("Gio", "Logout")