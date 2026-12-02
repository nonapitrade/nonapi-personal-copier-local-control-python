"""Delete one copy by its exact name.

Run: python copy/delete_one_copy.py
Python 3.9+; keep _copy_actions.py alongside this file.
"""

import sys
from _copy_actions import run_action

SERVER_ADDRESS = "http://127.0.0.1"
PORT = 52895
COPY_NAME = "DemoCopy"
TIMEOUT_SECONDS = 5
POLL_ATTEMPTS = 5

# POST /delete_one_copy
# Content-Type: application/json
# {"name": "DemoCopy"}
# Response: {"success": true, "message": "processed"}
# The copier removes this copy and its position mappings. The helper polls
# GET /query_all_copies until the name is absent.

if __name__ == "__main__":
    sys.exit(run_action(SERVER_ADDRESS, PORT, "delete_one_copy", TIMEOUT_SECONDS,
                        POLL_ATTEMPTS, name=COPY_NAME))
