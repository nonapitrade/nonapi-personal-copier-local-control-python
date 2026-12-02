"""Add one account to Nonapi copier and check that it appears in the account list.

Run: python account/add_one_account.py
Python 3.9+; keep _account_actions.py alongside this file.
"""

import sys
from _account_actions import run_action

SERVER_ADDRESS = "http://127.0.0.1"
PORT = 52895
ACCOUNT = {
    "platform": "MT5",
    "trade_account": "60072671",
    "login_password": "example-password",
    "server_name": "ExampleBroker-Demo",
}
TIMEOUT_SECONDS = 5
POLL_ATTEMPTS = 5

# POST /add_one_account
# Content-Type: application/json
# Body: ACCOUNT above. See the README for fields required by each platform.
# server_name also holds the Broker Name shown for cTrader in the UI.
# Response: {"success": true, "message": "processed"}
# The copier starts connecting. The helper polls GET /query_all_accounts for
# the account and platform. Inspect connection_status to check the login result.

if __name__ == "__main__":
    sys.exit(run_action(SERVER_ADDRESS, PORT, "add_one_account", TIMEOUT_SECONDS,
                        POLL_ATTEMPTS, payload=ACCOUNT))
