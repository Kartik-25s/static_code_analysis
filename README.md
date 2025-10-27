1.  **Which issues were the easiest to fix, and which were the hardest? Why?**
    The easiest issues were the minor style fixes caught by Flake8 and simple Pylint warnings, like fixing trailing whitespace, adding the final newline, and converting function names to snake\_case. These were quick changes that didn't affect the program's logic. The security fix of removing `eval()` was also easy—just delete the line! The hardest issue was the overall design flaw of the `global` statement (`W0603`). To properly fix it, I had to refactor the entire script into an `Inventory` class. This involved changing the code's structure completely and updating every function to work with `self._stock`, which was a much more complex task than any single-line fix.

2.  **Did the static analysis tools report any false positives? If so, describe one example.**
    Yes, they can feel like they report false positives, even when they're technically enforcing a good rule. A clear example was the initial warning about `W0603: Using the global statement`. In the tiny original script, using a simple global variable was the most direct way to share the inventory data. Pylint flagged it because, in large projects, globals are bad design. But for a simple file, it felt like an overreaction, forcing a complex class structure just to satisfy that one rule.

3.  **How would you integrate static analysis tools into your actual software development workflow?**
    I would integrate them at two key stages: local development and Continuous Integration (CI).
    * **Local:** I'd use a tool like `pre-commit` to automatically run Flake8 and a lightweight version of Pylint before a commit is even saved. This catches simple formatting and basic logic errors immediately, stopping them from ever entering the repository.
    * **CI Pipeline:** For every Pull Request, the full suite of tools—Pylint, Bandit, and Flake8—would run. The build process would be configured to fail if Bandit found any critical security issues or if the Pylint score dropped below a set standard (like 9.5). This acts as a final quality and security gate before code is merged.

4.  **What tangible improvements did you observe in the code quality, readability, or potential robustness after applying the fixes?**
    The improvements were huge:
    * **Robustness:** The code is much safer. Replacing the blanket `except:` with `except KeyError:` prevents the program from hiding actual crashes, and using `with open(...)` guarantees file closure, preventing resource leaks.
    * **Security:** Removing the dangerous `eval()` call eliminated a severe vulnerability that Bandit flagged immediately.
    * **Quality & Readability:** Moving the logic into the `Inventory` class was the biggest quality boost. It eliminated the messy global state, made the data flow clear, and using type hints, snake\_case, and docstrings made the entire file look professional and much easier to read and maintain.