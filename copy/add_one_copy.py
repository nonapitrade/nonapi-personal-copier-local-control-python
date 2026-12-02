"""Add an active copy between two existing accounts.

Run: python copy/add_one_copy.py
Python 3.9+; keep _copy_actions.py alongside this file.
"""

import sys
from _copy_actions import run_action

SERVER_ADDRESS = "http://127.0.0.1"
PORT = 52895
COPY = {
    "name": "DemoCopy",
    "leader_platform": "MT5",
    "leader_account": "60072671",
    "follower_platform": "MT4",
    "follower_account": "12345678",
    "lot_ratio": "1",
    "symbol_mapping_list": "",
    "applicable_symbols": "",
    "reverse_trade": False,
    "applicable_magic_list": "",
    "copy_tp_sl": True,
    "copy_price_mode": "By Price",
    "suffix_removed_le": "",
    "suffix_added_fl": "",
    "fixed_lot": 0,
}
TIMEOUT_SECONDS = 5
POLL_ATTEMPTS = 5

# POST /add_one_copy
# Content-Type: application/json
# Body: COPY above. Supply a unique name and two distinct accounts.
# Optional settings use the same field names and defaults as edit_one_copy.py.
# Response: {"success": true, "message": "processed"}
# The copy starts On. The helper polls GET /query_all_copies for the new name
# and prints the saved copy settings.

if __name__ == "__main__":
    sys.exit(run_action(SERVER_ADDRESS, PORT, "add_one_copy", TIMEOUT_SECONDS,
                        POLL_ATTEMPTS, payload=COPY))
