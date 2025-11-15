from graph import Graph
from person import Person

# Step 3a: Create people
people = [
    Person("Alice", "Female", "Loves cats", "public"),
    Person("Bob", "Male", "Coffee addict", "public"),
    Person("Charlie", "Male", "Traveler", "private"),
    Person("Diana", "Female", "Photographer", "public"),
    Person("Eve", "Female", "Gamer", "private")
]

# Step 3b: Initialize Graph
social_graph = Graph()

# Step 3c: Add vertices (people) to graph
for person in people:
    social_graph.addVertex(person.name)

# Step 3d: Add edges (following relationships)
social_graph.addEdge("Alice", "Bob")
social_graph.addEdge("Alice", "Diana")
social_graph.addEdge("Bob", "Alice")
social_graph.addEdge("Charlie", "Alice")
social_graph.addEdge("Diana", "Eve")

# Step 4: Menu-driven program
def display_menu():
    print("\n--- Social Media App Menu ---")
    print("1. View all users")
    print("2. View user profile")
    print("3. View followed accounts of a user")
    print("4. View followers of a user")
    print("5. Exit")

def view_all_users():
    print("All users:")
    for person in people:
        print(person.name)

def view_user_profile():
    username = input("Enter username: ")
    user = next((p for p in people if p.name == username), None)
    if user:
        print(f"Name: {user.name}")
        if user.privacy == "public":
            print(f"Gender: {user.gender}")
            print(f"Bio: {user.bio}")
            print(f"Privacy: {user.privacy}")
        else:
            print("Profile is private")
    else:
        print("User not found")

def view_followed_accounts():
    username = input("Enter username: ")
    following = social_graph.listOutgoingAdjacentVertex(username)
    print(f"{username} follows: {', '.join(following) if following else 'No one'}")

def view_followers():
    username = input("Enter username: ")
    followers = [v for v, outs in social_graph.vertices.items() if username in outs]
    print(f"{username} is followed by: {', '.join(followers) if followers else 'No one'}")

# Main loop
while True:
    display_menu()
    choice = input("Enter choice: ")
    if choice == "1":
        view_all_users()
    elif choice == "2":
        view_user_profile()
    elif choice == "3":
        view_followed_accounts()
    elif choice == "4":
        view_followers()
    elif choice == "5":
        print("Exiting...")
        break
    else:
        print("Invalid choice, try again")
