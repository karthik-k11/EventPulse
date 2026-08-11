from pathlib import Path
import shutil

from config import DESTINATION_FOLDERS


def apply_rule(file_path):
    """
    Applies the appropriate automation rule
    based on the file extension.

    Returns an automation result dictionary.
    """

    source_path = Path(file_path)

    file_name = source_path.name

    file_type = source_path.suffix.lower().replace(".", "").upper()

    if file_type == "":
        file_type = "UNKNOWN"

    rule_name = "No Rule"

    destination = "-"

    status = "Skipped"

    extension = source_path.suffix.lower()

    ##PDF Rule

    if extension == ".pdf":

        destination_folder = Path(
            DESTINATION_FOLDERS["documents"]
        )

        rule_name = "PDF Rule"

        destination = "Documents"

        status = move_file(
            source_path,
            destination_folder
        )

    ##CSV Rule
    elif extension == ".csv":

        destination_folder = Path(
            DESTINATION_FOLDERS["data"]
        )

        rule_name = "CSV Rule"

        destination = "Data"

        status = move_file(
            source_path,
            destination_folder
        )

    ##Image Rule
    elif extension in [
        ".jpg",
        ".jpeg",
        ".png",
        ".gif",
        ".bmp",
        ".webp"
    ]:

        destination_folder = Path(
            DESTINATION_FOLDERS["images"]
        )

        rule_name = "Image Rule"

        destination = "Images"

        status = move_file(
            source_path,
            destination_folder
        )

    return {

        "file_name": file_name,

        "file_type": file_type,

        "rule_name": rule_name,

        "destination": destination,

        "status": status

    }


def move_file(source_path, destination_folder):
    """
    Moves the file into the destination folder.
    """

    try:

        destination_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        destination_path = (
            destination_folder /
            source_path.name
        )

        shutil.move(
            str(source_path),
            str(destination_path)
        )

        return "Success"

    except Exception as error:

        print(error)

        return "Failed"