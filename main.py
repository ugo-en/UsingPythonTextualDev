"""
An App to show the current time.
"""

from datetime import datetime

from textual.app import App, ComposeResult
from textual.widgets import Digits


class ClockApp(App):
    """
    A Textual application that displays the current time.
    
    This app creates a simple clock interface that updates every second
    to show the current time in HH:MM:SS format.
    """
    
    # CSS styling for the application
    # Centers the screen content both horizontally and vertically
    # Sets the Digits widget width to auto so it fits its content
    CSS = """
    Screen { align: center middle; }
    Digits { width: auto; }
    """

    def compose(self) -> ComposeResult:
        """
        Compose the application's UI.
        
        This method is called when the app starts to create the initial
        widget hierarchy. It yields a Digits widget which will display
        the time.
        
        Returns:
            ComposeResult: A generator that yields widgets to be added to the app
        """
        # Create an empty Digits widget that will display the time
        yield Digits("")

    def on_ready(self) -> None:
        """
        Called when the application is ready to run.
        
        This method initialises the clock display and sets up a timer
        to update it every second.
        """
        # Update the clock immediately when the app is ready
        self.update_clock()
        # Set up an interval timer to update the clock every 1 second
        self.set_interval(1, self.update_clock)

    def update_clock(self) -> None:
        """
        Update the clock display with the current time.
        
        This method retrieves the current time, formats it as HH:MM:SS,
        and updates the Digits widget to display it.
        """
        # Get the current time
        clock = datetime.now().time()
        # Find the Digits widget and update it with the formatted time
        # %T is the format code for HH:MM:SS (24-hour format)
        self.query_one(Digits).update(f"{clock:%T}")


if __name__ == "__main__":
    # Create an instance of the ClockApp
    app = ClockApp()
    # Run the application
    app.run()