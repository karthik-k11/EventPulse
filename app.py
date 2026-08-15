from flask import Flask, render_template, request
import os
import csv
from flask import Response

from monitor import start_monitoring, stop_monitoring, activity_log
from config import create_destination_folders, DESTINATION_FOLDERS, AUTOMATION_RULES
from db import initialize_database, get_history, get_dashboard_statistics, clear_history, get_total_records, get_all_history, get_rule_statistics


app = Flask(__name__)

create_destination_folders()
initialize_database()

selected_folder = ""
monitoring = False


@app.route("/", methods=["GET", "POST"])
def home():

    global selected_folder
    global monitoring

    if request.method == "POST":

        action = request.form.get("action")

        if action == "save":

            selected_folder = request.form.get(
                "folder_path",
                ""
            ).strip().strip('"')

        elif action == "start":

            if (
                selected_folder
                and os.path.isdir(selected_folder)
                and not monitoring
            ):

                start_monitoring(selected_folder)
                monitoring = True

        elif action == "stop":

            if monitoring:

                stop_monitoring()
                monitoring = False

    dashboard = get_dashboard_statistics()

    return render_template(

        "index.html",

        selected_folder=selected_folder,

        monitoring=monitoring,

        activity_log=activity_log,

        files_processed=dashboard["files_processed"],

        automations_completed=dashboard["automations_completed"],

        files_skipped=dashboard["files_skipped"],

        most_processed_type=dashboard["most_processed_type"]

    )


@app.route("/history")
def history():

    search = request.args.get(
        "search",
        ""
    ).strip()

    status = request.args.get(
        "status",
        ""
    ).strip()

    page = request.args.get(
        "page",
        1,
        type=int
    )

    if page < 1:
        page = 1

    history_data = get_history(
        page=page,
        per_page=10,
        search=search,
        status=status
    )

    total_records = get_total_records(
        search=search,
        status=status
    )

    total_pages = max(
        1,
        (total_records + 9) // 10
    )

    if page > total_pages:
        page = total_pages

        history_data = get_history(
            page=page,
            per_page=10,
            search=search,
            status=status
        )

    return render_template(

        "history.html",

        history_data=history_data,

        search=search,

        status=status,

        page=page,

        total_pages=total_pages,

        total_records=total_records

    )

@app.route("/clear-history", methods=["POST"])
def clear_history_route():

    clear_history()

    return history()

@app.route("/export-history")
def export_history():

    search = request.args.get(
        "search",
        ""
    ).strip()

    status = request.args.get(
        "status",
        ""
    ).strip()

    history = get_all_history(
        search=search,
        status=status
    )

    def generate():

        yield (
            "Processed At,File,Type,Rule,"
            "Destination,Status\n"
        )

        for row in history:

            values = []

            for value in row:

                value = str(value).replace(
                    '"',
                    '""'
                )

                values.append(
                    f'"{value}"'
                )

            yield ",".join(values) + "\n"

    return Response(

        generate(),

        mimetype="text/csv",

        headers={
            "Content-Disposition":
            "attachment; "
            "filename=eventpulse_history.csv"
        }

    )


@app.route("/settings")
def settings():
    rule_statistics = get_rule_statistics()

    return render_template(

        "settings.html",

        selected_folder=selected_folder,

        monitoring=monitoring,

        documents_folder=DESTINATION_FOLDERS["documents"],

        data_folder=DESTINATION_FOLDERS["data"],

        images_folder=DESTINATION_FOLDERS["images"],

        automation_rules=AUTOMATION_RULES,

        rule_statistics=rule_statistics

    )


if __name__ == "__main__":

    app.run(debug=True)