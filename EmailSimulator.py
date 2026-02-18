import datetime


class Email:
    def __init__(self, sender, receiver, subject, body) -> None:
        self.sender: "User" = sender
        self.receiver: "User" = receiver
        self.subject: str = subject
        self.timestamp: datetime.datetime = datetime.datetime.now()
        self.body: str = body
        self.read: bool = False

    def mark_as_read(self) -> None:
        """Marks the email as read."""
        self.read = True

    def display_full_email(self) -> None:
        """Displays the full email content and marks it as read."""
        self.mark_as_read()
        print("\n--- Email ---")
        print(f"From: {self.sender.name}")
        print(f"To: {self.receiver.name}")
        print(f"Subject: {self.subject}")
        print(f"Received: {self.timestamp.strftime('%Y-%m-%d %H:%M')}")
        print(f"Body: {self.body}")
        print("------------\n")

    def __str__(self) -> str:
        """String representation of the email."""
        status = "Read" if self.read else "Unread"
        return f"[{status}] From: {self.sender.name} | Subject: {self.subject} | Time: {self.timestamp.strftime('%Y-%m-%d %H:%M')}"


class User:
    def __init__(self, name) -> None:
        self.name = name
        self.inbox = (
            Inbox()
        )  # instance of Inbox class and acts as a container for received emails

    def send_email(self, receiver, subject, body) -> None:
        email = Email(sender=self, receiver=receiver,
                      subject=subject, body=body)
        # calls the receive_email method of the receiver's inbox to store the email
        receiver.inbox.receive_email(email)
        # confirms email sent
        print(f"Email sent from {self.name} to {receiver.name}!\n")

    def check_inbox(self) -> None:
        """Displays the user's inbox."""
        print(f"\n{self.name}'s Inbox:")
        self.inbox.list_emails()

    def read_email(self, index) -> None:
        """Reads an email by its index (1-based)."""
        self.inbox.read_email(index)

    def delete_email(self, index) -> None:
        """Deletes an email by its index (1-based)."""
        self.inbox.delete_email(index)


class Inbox:
    def __init__(self) -> None:
        self.emails = []

    def receive_email(self, email) -> None:
        self.emails.append(email)

    def list_emails(self) -> None:
        """Lists all emails in the inbox."""
        if not self.emails:
            print("Your inbox is empty.\n")
            return
        print("\nYour Emails:")
        for i, email in enumerate(self.emails, start=1):
            print(f"{i}. {email}")

    def read_email(self, index) -> None:
        """Reads an email by its index (1-based)."""
        if not self.emails:
            print("Inbox is empty.\n")
            return
        actual_index = index - 1  # convert to 0-based index
        if actual_index < 0 or actual_index >= len(self.emails):
            print("Invalid email number.\n")
            return
        # marks as read and displays email
        self.emails[actual_index].display_full_email()

    def delete_email(self, index) -> None:
        """Deletes an email by its index (1-based)."""
        if not self.emails:
            print("Inbox is empty.\n")
            return
        actual_index = index - 1
        if actual_index < 0 or actual_index >= len(self.emails):
            print("Invalid email number.\n")
            return
        del self.emails[actual_index]  # removes email from the list
        print("Email deleted.\n")


def main() -> None:
    tory = User("Tory")
    ramy = User("Ramy")

    tory.send_email(ramy, "Hello", "Hi Ramy, just saying hello!")
    ramy.send_email(tory, "Re: Hello", "Hi Tory, hope you are fine.")

    ramy.check_inbox()
    ramy.read_email(1)
    ramy.delete_email(1)
    ramy.check_inbox()


if __name__ == "__main__":
    # The classes above simulate a simple email system with Users, Emails, and an Inbox.
    main()


# Put in mind that anything isn't initialized inside in the init method is a method that can be called on the class instance and their parameters.
# current_time = datetime.datetime.now()
# print(current_time.strftime('%H:%M:%S'))
