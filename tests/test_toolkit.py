from pathlib import Path
import sys


BASE_PATH = Path(__file__).resolve().parent.parent
SRC_PATH = BASE_PATH / "src"

sys.path.append(str(SRC_PATH))

from log_parser import parse_failed_ssh_logins


def test_parse_failed_ssh_logins() -> None:
    test_log_path = BASE_PATH / "data" / "test_auth.log"

    test_log_path.write_text(
        "May 27 10:01:12 server sshd[1234]: Failed password for root from 192.168.1.45 port 54321 ssh2\n"
        "May 27 10:02:18 server sshd[1235]: Failed password for admin from 10.0.0.23 port 54322 ssh2\n"
        "May 27 10:03:24 server sshd[1236]: Accepted password for ismael from 192.168.1.10 port 54323 ssh2\n"
        "May 27 10:04:30 server sshd[1237]: Failed password for root from 192.168.1.45 port 54324 ssh2\n",
        encoding="utf-8",
    )

    result = parse_failed_ssh_logins(str(test_log_path))

    assert result["192.168.1.45"] == 2
    assert result["10.0.0.23"] == 1
    assert "192.168.1.10" not in result

    test_log_path.unlink()