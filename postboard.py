"""PostBoard: a terminal-based community board (data is kept in memory only)."""
from datetime import date, datetime

MAX_LOGIN_ATTEMPTS = 3
DATE_FORMAT = "%d-%m-%Y"

users = {}  # {username: password}
posts = []  # [{"author": ..., "title": ..., "date": ..., "description": ...}]


def get_non_empty(prompt):
    """Ask until the user types something that is not blank."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def get_date():
    """Return today's date if left blank, otherwise a valid DD-MM-YYYY date."""
    while True:
        value = input("Date (DD-MM-YYYY, Enter for today): ").strip()
        if not value:
            return date.today().strftime(DATE_FORMAT)
        try:
            return datetime.strptime(value, DATE_FORMAT).strftime(DATE_FORMAT)
        except ValueError:
            print("Invalid date. Example: 25-12-2026")


def register():
    print("\n--- Register ---")
    username = get_non_empty("Username: ").lower()
    if username in users:
        print("Username already exists. Try another one.")
        return
    users[username] = get_non_empty("Password: ")
    print(f"User '{username}' registered successfully.")


def login():
    """Return the username on success, otherwise None."""
    print("\n--- Login ---")
    if not users:
        print("No users yet. Please register first.")
        return None
    for attempt in range(1, MAX_LOGIN_ATTEMPTS + 1):
        username = get_non_empty("Username: ").lower()
        password = get_non_empty("Password: ")
        if users.get(username) == password:
            print(f"Welcome, {username}!")
            return username
        print(f"Wrong username or password. Attempts left: {MAX_LOGIN_ATTEMPTS - attempt}")
    print("Too many failed attempts. Returning to main menu.")
    return None


def create_post(author):
    print("\n--- New Post ---")
    post = {
        "author": author,
        "title": get_non_empty("Title: "),
        "description": get_non_empty("Description: "),
        "date": get_date(),
    }
    posts.append(post)
    print("Post created successfully.")


def show_posts(post_list):
    if not post_list:
        print("No posts found.")
        return
    for number, post in enumerate(post_list, start=1):
        print("\n" + "=" * 45)
        print(f"Post #{number}")
        print(f"Author      : {post['author']}")
        print(f"Title       : {post['title']}")
        print(f"Date        : {post['date']}")
        print(f"Description : {post['description']}")
    print("=" * 45)


def search_posts():
    print("\n--- Search Posts ---")
    username = get_non_empty("Username to search: ").lower()
    if username not in users:
        print("No such user.")
        return
    show_posts([post for post in posts if post["author"] == username])


def user_menu(username):
    while True:
        print(f"\n--- PostBoard ({username}) ---")
        print("1. Create Post\n2. View All Posts\n3. Search by Username\n4. Logout")
        choice = input("Choice: ").strip()
        if choice == "1":
            create_post(username)
        elif choice == "2":
            show_posts(posts)
        elif choice == "3":
            search_posts()
        elif choice == "4":
            print("Logged out.")
            break
        else:
            print("Invalid choice. Enter 1-4.")


def main():
    while True:
        print("\n=== Welcome to PostBoard ===")
        print("1. Register\n2. Login\n3. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            register()
        elif choice == "2":
            username = login()
            if username:
                user_menu(username)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1-3.")


if __name__ == "__main__":
    main()
