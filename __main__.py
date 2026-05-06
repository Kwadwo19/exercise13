
import json
import os
from datetime import datetime


def task_1_append_logger():
    print("--- Task 1: Append Logger ---")
    note = input("Enter a note for the log: ")

    # Append note with timestamp
    with open("session_log.txt", "a") as file:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{timestamp}] {note}\n")

    # Read and print entire file
    print("\n--- Log History ---")
    with open("session_log.txt", "r") as file:
        print(file.read())


def task_2_word_count_utility():
    print("\n--- Task 2: Word Count Utility ---")

    text = "Knowledge is Power. Go Lightning! Python makes data easy."

    # Create/write file
    with open("lehman_motto.txt", "w") as file:
        file.write(text)

    # Read file and count words
    with open("lehman_motto.txt", "r") as file:
        content = file.read()
        words = content.split()
        print("Word count:", len(words))


def task_3_api_status_checker():
    print("\n--- Task 3: API Status Checker ---")

    url = "https://jsonplaceholder.typicode.com/posts/101"

    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            data = response.json()
            print("Data:", json.dumps(data, indent=2))
        elif response.status_code == 404:
            print("Error: Post not found.")
        else:
            print(f"Unexpected status code: {response.status_code}")

    except requests.exceptions.Timeout:
        print("Error: Request timed out.")
    except requests.exceptions.RequestException as e:
        print("Network error:", e)


def task_4_data_filtering():
    print("\n--- Task 4: Data Filtering ---")

    url = "https://jsonplaceholder.typicode.com/users"

    try:
        response = requests.get(url)
        users = response.json()

        print("Users living in Suites:")
        for user in users:
            address = user.get("address", {})
            suite = address.get("suite", "")

            if "Suite" in suite:
                print(user.get("name"))

    except requests.exceptions.RequestException as e:
        print("Error fetching data:", e)


def task_5_integration_report():
    print("\n--- Task 5: Integration Report ---")

    url = "https://jsonplaceholder.typicode.com/posts/1"

    try:
        response = requests.get(url)
        data = response.json()

        title = data.get("title", "")
        body = data.get("body", "")

        with open("api_report.txt", "w") as file:
            file.write("=== API REPORT ===\n\n")
            file.write(f"Title:\n{title}\n\n")
            file.write(f"Body:\n{body}\n")

        print("Report Generated")

    except requests.exceptions.RequestException as e:
        print("Error:", e)


if __name__ == "__main__":
    # Uncomment to test
    # task_1_append_logger()
    # task_2_word_count_utility()
    # task_3_api_status_checker()
    # task_4_data_filtering()
    # task_5_integration_report()
    pass