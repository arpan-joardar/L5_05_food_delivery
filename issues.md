# Issues found

Line numbers refer to the starter version of `delivery_system.py`.

| Issue | Type | Line(s) | Description | Fix Approach |
| --- | --- | --- | --- | --- |
| Bandit B301 | Security (medium) | 49 | Loading an untrusted pickle file can execute code. | Load the backup as JSON and convert the order IDs back to integers. |
| Bandit B403 | Security (low) | 2, 42–49 | The backup used the pickle module. | Save and restore `orders.json` with the `json` module. |
| Bandit B110, Pylint W0702, Flake8 E722 | Error handling (low) | 21–25 | The bare `except` hid failures. The function also accepted invalid statuses. | Check the order ID and status first and return `False` for an invalid update. |
| Pylint W0102 | Bug | 11, 17 | The default history list was shared across calls. | Default to `None` and append only when the caller provides a list. |
| Pylint W0718 | Error handling | 27–33 | The menu loader caught every `Exception`. | Fall back to the default menu for file errors and invalid menu JSON. |
| Pylint W1514 and R1732 | File handling | 30, 43, 49 | The files were opened without `with`, and the menu file had no explicit encoding. | Use `with open(...)` and UTF-8 for the JSON files. |
| Pylint W0603 and C0103 | State and naming | 7, 12, 28, 48, 51 | Functions reassigned globals and `printQueue` used camel case. An ID could be reused after restoring orders in a new run. | Update the existing dictionaries, get the next ID from the current queue, and rename the function to `print_queue`. |
| Pylint C0114, C0116 and C0209 | Readability | 1, 11–56, 52 | The module and functions lacked docstrings, and the queue heading used `%` formatting. | Add short docstrings and use an f-string. |
| Flake8 E302, E305 and E501 | Style | 11–70 | Top-level functions needed more spacing, and two lines exceeded 79 characters. | Use two blank lines around top-level functions and wrap long statements. |
| Invalid orders | Bug found by running the script | 11–16, 59–60 | Sushi was charged a default price of 99, and an order with a blank customer and no items was accepted. | Reject unknown dishes, blank names and empty orders before adding them to the queue. |
