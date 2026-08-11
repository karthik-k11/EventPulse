from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from pathlib import Path
from datetime import datetime
import time

from rules import apply_rule
from db import save_automation_result


observer = None

activity_log = []

##Prevent processing the same file repeatedly
recently_processed = {}

PROCESS_DELAY = 2


class EventHandler(FileSystemEventHandler):

    def on_created(self, event):

        if event.is_directory:
            return

        process_file(event.src_path)

    def on_moved(self, event):

        if event.is_directory:
            return

        process_file(event.dest_path)

    def on_modified(self, event):
        pass

    def on_deleted(self, event):
        pass


def should_process(file_path):
    """
    Prevent duplicate processing of the same file.
    """

    current_time = time.time()

    file_path = str(Path(file_path))

    if file_path in recently_processed:

        elapsed = current_time - recently_processed[file_path]

        if elapsed < PROCESS_DELAY:

            return False

    recently_processed[file_path] = current_time

    return True


def process_file(file_path):
    """
    Process a detected file only once.
    """

    if not should_process(file_path):
        return

    automation_result = apply_rule(file_path)

    if automation_result["file_name"] == "New Text Document.txt":
        return

    activity_log.insert(
        0,
        {
            "file_name": automation_result["file_name"],
            "destination": automation_result["destination"],
            "status": automation_result["status"],
            "time": datetime.now().strftime("%I:%M %p")
        }
    )

    if len(activity_log) > 20:
        activity_log.pop()

    save_automation_result(

        file_name=automation_result["file_name"],

        file_type=automation_result["file_type"],

        rule_name=automation_result["rule_name"],

        destination=automation_result["destination"],

        status=automation_result["status"],

        processed_at=datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

    )

    print(
        f"[{automation_result['status']}] "
        f"{automation_result['file_name']} "
        f"→ "
        f"{automation_result['destination']}"
    )


def start_monitoring(folder_path):

    global observer

    if observer is not None:
        return

    event_handler = EventHandler()

    observer = Observer()

    observer.schedule(
        event_handler,
        folder_path,
        recursive=False
    )

    observer.start()

    print(f"\nMonitoring Started : {folder_path}")


def stop_monitoring():

    global observer

    if observer is not None:

        observer.stop()

        observer.join()

        observer = None

        print("\nMonitoring Stopped")