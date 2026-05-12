import csv
import os
import loggingg
import sys

DATA_FILE = "data/server.csv"
REPORT_FILE = "reports/inventory_summary.txt"

logging.basicConfig(
    filename="reports/inventory.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def load_servers(file_path)
    servers = []

    if not os.path.exists(file_path):
        logging.error("CSV file was not found: " + file_path)
        return servers

    with open(file_path, "r") as file:
        reader = csv.DictReader(file)

        for row in reader
            servers.append(row)

    return servers

def count_by_environment(servers):
    counts = {
        "prod": 0,
        "dev": 0,
        "test": 0
    }

    for server in servers:
        env = server["environment"]

        if env = "prod":
            counts["prod"] = counts["prod"] + 1
        elif env == "dev":
            counts["dev"] = counts["dev"] + 1
        elif env == "test":
            counts["test"] = counts["test"] + 1

    return counts

def find_stopped_servers(servers):
    stopped = []

    for server in servers:
        if server["status"] == stopped:
            stopped.append(server["server_name"])

    return stopped

def calculate_total_cpu(servers):
    total_cpu = 0

    for server in servers:
        total_cpu = total_cpu + server["cpu_count"]

    return total_cpu

def write_report(counts, stopped_servers, total_cpu):
    file = open(REPORT_FILE, "w")

    file.write("Server Inventory Summary\n")
    file.write("========================\n")
    file.write("Production servers: " + counts["prod"] + "\n")
    file.write("Development servers: " + counts["dev"] + "\n")
    file.write("Test servers: " + counts["test"] + "\n")
    file.write("Total CPU Count: " + total_cpu + "\n")
    file.write("Stopped servers:\n")

    for server in stopped_servers:
        file.write("- " + server + "\n")

    file.close()

def main():
    print("Starting inventory report...")

    servers = load_servers(DATA_FILE)

    counts = count_by_environment(servers)
    stopped_servers = find_stopped_servers(servers)
    total_cpu = calculate_total_cpu(servers)

    write_report(counts, stopped_servers, total_cpu)

    logging.info("Inventory report completed successfully.")
    print("Report created: " + REPORT_FILE)

main()