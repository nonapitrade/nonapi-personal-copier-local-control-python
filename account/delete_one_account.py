"""Delete one account and every copy that uses it as leader or follower.

Run: python account/delete_one_account.py
Python 3.9+; keep _account_actions.py alongside this file.
"""

import sys
from _account_actions import run_action

SERVER_ADDRESS = "http://127.0.0.1"
PORT = 52895
ACCOUNT = "60072671"
PLATFORM = "MT5"
TIMEOUT_SECONDS = 5
POLL_ATTEMPTS = 5

# POST /delete_one_account
# Content-Type: application/json
# {"account": "60072671", "platform": "MT5"}
# Response: {"success": true, "message": "processed"}
# The copier removes the account, its linked copies, and their position mappings.
# The helper polls GET /query_all_accounts until the selected account is absent.

if __name__ == "__main__":
    sys.exit(run_action(SERVER_ADDRESS, PORT, "delete_one_account", TIMEOUT_SECONDS,
                        POLL_ATTEMPTS, account=ACCOUNT, platform=PLATFORM))
