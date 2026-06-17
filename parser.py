from dataclasses import dataclass
from pathlib import Path
import re


LOG_PATTERN = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2}) "
    r"(?P<time>\d{2}:\d{2}:\d{2}) "
    r"(?P<event>[A-Z_]+) "
    r"user=(?P<user>\S+) "
    r"ip=(?P<ip>\S+)$"
)


@dataclass
class LogEntry:
    date: str
    time: str
    event: str
    user: str
    ip: str
    source_file: str
    line_number: int


def parse_line(line, source_file, line_number=0):
    match = LOG_PATTERN.match(line.strip())
    if not match:
        return None

    data = match.groupdict()
    return LogEntry(
        date=data["date"],
        time=data["time"],
        event=data["event"],
        user=data["user"],
        ip=data["ip"],
        source_file=source_file,
        line_number=line_number,
    )


def parse_log_file(file_path):
    entries = []
    invalid_lines = []

    with open(file_path, "r", encoding="utf-8") as log_file:
        for line_number, line in enumerate(log_file, start=1):
            entry = parse_line(line, Path(file_path).name, line_number)
            if entry:
                entries.append(entry)
            elif line.strip():
                invalid_lines.append((line_number, line.strip()))

    return entries, invalid_lines


def parse_logs_folder(logs_folder):
    logs_path = Path(logs_folder)
    all_entries = []
    all_invalid_lines = {}

    if not logs_path.exists():
        return all_entries, all_invalid_lines

    for file_path in sorted(logs_path.glob("*.log")):
        entries, invalid_lines = parse_log_file(file_path)
        all_entries.extend(entries)

        if invalid_lines:
            all_invalid_lines[file_path.name] = invalid_lines

    return all_entries, all_invalid_lines
