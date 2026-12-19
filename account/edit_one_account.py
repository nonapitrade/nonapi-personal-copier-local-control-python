"""Edit login settings for one account in Nonapi copier, then check its paused status.

Run: python account/edit_one_account.py
Python 3.9+; keep _account_actions.py alongside this file.
"""

import sys
from _account_actions import run_action

SERVER_ADDRESS = "http://127.0.0.1"
PORT = 52895
ACCOUNT = {
    "platform": "MT5",
    "trade_account": "60072671",
    "login_password": "new-example-password",
    # "server_name": "ExampleBroker-Demo",
}
TIMEOUT_SECONDS = 5
POLL_ATTEMPTS = 5

# POST /edit_one_account
# Content-Type: application/json
# {"trade_account": "60072671", "platform": "MT5", "login_password": "new-example-password"}
# Response: {"success": true, "message": "processed"}
# trade_account and platform select the existing account. Add the login settings
# to change to ACCOUNT. Omitted settings keep their current values.
# Field names match add_one_account.py, including server_name for cTrader.
# For DxTrade and MatchTrader, login_username and login_url can also be edited;
# login_url must contain the broker's HTTPS Login Url, as in the account UI.
# Example: {"trade_account": "123456", "platform": "MatchTrader",
#           "login_url": "https://matchtrader.example.com"}
# Use "DxTrade" for a DxTrade account. Do not send server_name or demo_or_live
# for either platform.
# Saving the edit pauses the account, as in the UI.
# The helper polls POST /query_one_account for Paused. Use start_one_account.py
# with the same account and platform when you are ready to reconnect.

if __name__ == "__main__":
    sys.exit(run_action(SERVER_ADDRESS, PORT, "edit_one_account", TIMEOUT_SECONDS,
                        POLL_ATTEMPTS, payload=ACCOUNT))
