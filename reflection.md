# Reflection

## 1. What is static code analysis, and why is it useful?

Static code analysis checks the source code without running it. It helps find bugs, security risks and style issues early. For example, Pylint noticed that `create_order` reused the same default history list across calls.

## 2. What did Pylint, Bandit, and Flake8 each contribute?

Pylint flagged the shared list, broad exception handling and file handling. Bandit spotted the unsafe pickle load and the exception that was silently ignored. Flake8 caught missing blank lines and long lines. It also flagged the bare `except`. After the fixes, Pylint went from 6.27 to 10.00 and both Bandit and Flake8 reported zero issues.

## 3. Which issues were most important, and how were they fixed?

The pickle load was the biggest security problem because an untrusted backup could execute code. I switched the backup to JSON and converted the order IDs back to integers during restore. I also checked order IDs and statuses before updates, and made order creation reject unknown dishes and empty orders.

## 4. What did you learn, and what are the limitations of static analysis?

The tools caught problems in the code, but they missed that the program charged 99 for sushi and let Ravi's order have the status `teleported`. Running the script showed those problems. Running it again after the fixes helped check that the queue, revenue and backup still worked.
