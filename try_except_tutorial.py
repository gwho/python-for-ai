"""
=============================================================================
  PYTHON EXCEPTION HANDLING: A CONCEPTUAL TUTORIAL
=============================================================================
  Author: Tutorial
  Philosophy: Generation-Then-Comprehension
    - Each concept is shown working first, then dissected and explained.
    - The goal is to understand WHY Python's exception system is designed
      the way it is, not just to memorize syntax.
=============================================================================
"""

import logging
import time
import contextlib

# Configure logging once for the whole tutorial
logging.basicConfig(
    level=logging.DEBUG,
    format="%(levelname)s | %(name)s | %(message)s"
)
logger = logging.getLogger("try_except_tutorial")


# =============================================================================
# SECTION 1: CONCEPTUAL FOUNDATION
# =============================================================================
#
# Before writing a single try-except, we need to understand the PROBLEM it
# solves and the mental model behind it.
# =============================================================================

def section1_conceptual_foundation():
    print("\n" + "="*70)
    print("SECTION 1: CONCEPTUAL FOUNDATION")
    print("="*70)

    # -------------------------------------------------------------------------
    # 1.1  THE PROBLEM: Programs operate on assumptions about the world
    # -------------------------------------------------------------------------
    #
    # Every line of code makes implicit assumptions:
    #   - "This file exists"
    #   - "This string is a valid integer"
    #   - "This network service is reachable"
    #
    # When an assumption breaks at runtime, Python raises an exception.
    # Without any handling, the entire program halts with a traceback.
    # Exception handling lets you RESPOND to broken assumptions instead of
    # crashing — or, when crashing is the right answer, crash informatively.

    print("\n--- 1.1  The Problem: Unhandled vs. Handled Failure ---")

    # Generate: observe what an unhandled error looks like (safely)
    def risky_parse(text):
        return int(text)   # assumes text is always a valid integer

    try:
        result = risky_parse("hello")  # breaks the assumption
    except ValueError as e:
        # This is what Python would print without handling + a crash:
        print(f"  [Unhandled would crash] ValueError: {e}")

    # With handling, the program continues and can report something useful.
    print("  Program continued despite the error — that's the goal.")

    # -------------------------------------------------------------------------
    # 1.2  SYNTAX ERRORS vs. RUNTIME EXCEPTIONS — a critical distinction
    # -------------------------------------------------------------------------
    #
    # Python processes source code in two phases:
    #
    #   PHASE 1 — Compilation (parse time):
    #     Python reads your source file and converts it to bytecode.
    #     If it finds structurally invalid code (e.g., `def foo(`), it raises
    #     a SyntaxError before any code runs. You CANNOT catch a SyntaxError
    #     in the same file — the file never executes.
    #
    #   PHASE 2 — Execution (runtime):
    #     Python runs the compiled bytecode. Errors here are EXCEPTIONS.
    #     They arise from logic, data, or environment conditions. These are
    #     the errors that try-except is designed to handle.
    #
    # WHY this distinction matters:
    #   SyntaxErrors are programmer mistakes caught before deployment.
    #   Runtime exceptions are conditions a correct program may still face
    #   (missing file, bad user input, network timeout). Handling strategy
    #   differs fundamentally.

    print("\n--- 1.2  Syntax Errors vs. Runtime Exceptions ---")
    print("  SyntaxError: caught by the parser BEFORE execution")
    print("               cannot be caught with try-except in the same file")
    print("  RuntimeError: raised DURING execution of valid code")
    print("                try-except is designed for these")

    # Example of a runtime exception you CAN catch:
    data = {"key": "value"}
    try:
        _ = data["missing_key"]   # valid syntax; fails at runtime
    except KeyError as e:
        print(f"  Runtime KeyError caught cleanly: {e}")

    # -------------------------------------------------------------------------
    # 1.3  PYTHON'S EXCEPTION HIERARCHY
    # -------------------------------------------------------------------------
    #
    # Python organizes all exceptions in a class hierarchy:
    #
    #   BaseException
    #   ├── SystemExit            ← raised by sys.exit()
    #   ├── KeyboardInterrupt     ← raised by Ctrl+C
    #   ├── GeneratorExit         ← raised inside generators on .close()
    #   └── Exception             ← base for all "normal" exceptions
    #       ├── ValueError
    #       ├── TypeError
    #       ├── KeyError
    #       ├── FileNotFoundError
    #       ├── OSError
    #       │   └── IOError      ← alias for OSError
    #       ├── RuntimeError
    #       ├── StopIteration
    #       └── ... many more
    #
    # WHY BaseException exists separately from Exception:
    #   SystemExit and KeyboardInterrupt are signals that the process should
    #   terminate. They inherit from BaseException, NOT Exception, so that
    #   `except Exception` does NOT accidentally swallow a Ctrl+C or sys.exit().
    #   This is a deliberate safety valve in the design.
    #
    # PRACTICAL RULE:
    #   - Almost always catch `Exception` or a specific subclass.
    #   - Rarely (if ever) catch `BaseException` directly.

    print("\n--- 1.3  Exception Hierarchy ---")
    print("  BaseException")
    print("  ├── SystemExit        (don't catch — it's a shutdown signal)")
    print("  ├── KeyboardInterrupt (don't catch — it's a user abort signal)")
    print("  └── Exception         (catch this or its subclasses)")

    # Demonstrate that Exception does NOT catch KeyboardInterrupt:
    print("\n  `except Exception` will NOT catch KeyboardInterrupt or SystemExit.")
    print("  This is intentional — they signal program termination, not errors.")

    # Demonstrate MRO / isinstance relationship:
    try:
        raise ValueError("bad value")
    except Exception as e:
        # ValueError IS-A Exception IS-A BaseException
        print(f"\n  isinstance(ValueError(), Exception)  = {isinstance(e, Exception)}")
        print(f"  isinstance(ValueError(), BaseException) = {isinstance(e, BaseException)}")
        print(f"  Exception class name: {type(e).__name__}")

    # -------------------------------------------------------------------------
    # 1.4  STACK UNWINDING AND EXCEPTION PROPAGATION
    # -------------------------------------------------------------------------
    #
    # When an exception is raised, Python begins "unwinding the call stack":
    #
    #   1. Python looks for a matching except clause in the CURRENT frame.
    #   2. If none found, it moves to the CALLER's frame.
    #   3. It keeps moving up the stack until it finds a handler or reaches
    #      the top level — at which point Python prints the traceback and exits.
    #
    # Visualized:
    #
    #   main()
    #     └─ read_file()
    #          └─ parse_line()
    #               └─ ValueError raised  ← exception born here
    #          ← no handler in parse_line, propagates up
    #     ← no handler in read_file, propagates up
    #   ← caught in main() finally
    #
    # The traceback you see IS this stack — reading bottom-to-top, the deepest
    # frame (where the error actually occurred) is at the bottom.

    print("\n--- 1.4  Stack Unwinding and Propagation ---")

    def parse_line(line):
        # Deepest frame — exception originates here
        return int(line.strip())

    def read_file_mock(lines):
        # Middle frame — no handler; exception propagates up
        results = []
        for line in lines:
            results.append(parse_line(line))
        return results

    def main_mock():
        # Top frame — exception is finally caught here
        try:
            data = read_file_mock(["10", "20", "bad_data", "40"])
            return data
        except ValueError as e:
            print(f"  Caught in main_mock after propagating through 2 frames: {e}")
            return []

    main_mock()
    print("  Notice: the traceback would show all 3 frames (parse_line,")
    print("          read_file_mock, main_mock) with line numbers.")
    print("  Read tracebacks bottom-to-top: the LAST frame is where it broke.")


# =============================================================================
# SECTION 2: CORE MECHANICS
# =============================================================================

def section2_core_mechanics():
    print("\n" + "="*70)
    print("SECTION 2: CORE MECHANICS")
    print("="*70)

    # -------------------------------------------------------------------------
    # 2.1  BASIC try-except ANATOMY
    # -------------------------------------------------------------------------
    #
    # try:
    #     <guarded code>        ← the code that MIGHT raise
    # except SomeError:
    #     <recovery code>       ← runs ONLY if SomeError (or subclass) is raised
    #
    # Role of each component:
    #   try    — defines the scope of monitored code; execution enters here
    #             and Python "arms" the exception machinery
    #   except — a pattern-match on exception TYPE; Python picks the FIRST
    #             clause whose type matches (isinstance check)
    #
    # WHY not just use if-statements?
    #   Exceptions decouple error detection from error handling. The code that
    #   detects the problem (deep in a library) doesn't need to know how the
    #   caller wants to handle it. This separation is the core design insight.

    print("\n--- 2.1  Basic try-except Anatomy ---")

    def safe_divide(a, b):
        try:
            result = a / b           # guarded: might raise ZeroDivisionError
        except ZeroDivisionError:
            print("  Cannot divide by zero — returning None")
            return None
        return result                # only reached if no exception

    print(f"  10 / 2 = {safe_divide(10, 2)}")
    print(f"  10 / 0 = {safe_divide(10, 0)}")

    # -------------------------------------------------------------------------
    # 2.2  MULTIPLE EXCEPT CLAUSES — ordering and specificity
    # -------------------------------------------------------------------------
    #
    # You can have multiple except clauses. Python checks them top-to-bottom
    # and uses the FIRST match. Because exception types form a hierarchy, more
    # SPECIFIC types must come before more GENERAL ones.
    #
    # WRONG order — bug waiting to happen:
    #   except Exception:   ← catches everything first
    #   except ValueError:  ← never reached
    #
    # CORRECT order — specific before general:
    #   except ValueError:  ← catches only ValueError
    #   except Exception:   ← catches anything else

    print("\n--- 2.2  Multiple except Clauses (Order Matters) ---")

    def parse_record(text):
        try:
            parts = text.split(",")
            name = parts[0]
            age = int(parts[1])     # ValueError if not a number
            score = parts[2]        # IndexError if too few fields
            return name, age, score
        except ValueError as e:
            # Specific: handles bad number conversion
            print(f"  [ValueError] Bad number in record '{text}': {e}")
            return None
        except IndexError:
            # Specific: handles too-few fields
            print(f"  [IndexError] Record '{text}' is missing fields")
            return None
        except Exception as e:
            # General fallback — catches anything unexpected
            print(f"  [Unexpected] {type(e).__name__}: {e}")
            return None

    parse_record("Alice,30,A")       # success path
    parse_record("Bob,not_a_num,B")  # ValueError
    parse_record("Carol")            # IndexError

    # -------------------------------------------------------------------------
    # 2.3  GROUPING EXCEPTIONS — tuple syntax
    # -------------------------------------------------------------------------
    #
    # When two exceptions require identical handling, group them in a tuple
    # instead of duplicating the handler body. This is cleaner and reduces the
    # risk of the two handlers diverging over time.

    print("\n--- 2.3  Grouping Exceptions ---")

    def load_setting(config, key):
        try:
            return int(config[key])
        except (KeyError, ValueError) as e:
            # Both missing key AND bad value result in a default — same handling
            print(f"  Using default (0): {type(e).__name__} — {e}")
            return 0

    config = {"timeout": "thirty", "retries": "3"}
    print(f"  timeout setting: {load_setting(config, 'timeout')}")  # ValueError
    print(f"  port setting:    {load_setting(config, 'port')}")     # KeyError
    print(f"  retries setting: {load_setting(config, 'retries')}")  # success

    # -------------------------------------------------------------------------
    # 2.4  EXCEPTION OBJECT ANATOMY — what `as e` gives you
    # -------------------------------------------------------------------------
    #
    # `except SomeError as e:` binds the exception INSTANCE to `e`.
    # Every exception instance carries:
    #   e.args          — tuple of constructor arguments (usually a message)
    #   str(e)          — human-readable message (most common)
    #   type(e).__name__ — class name as string
    #   e.__traceback__ — traceback object (for programmatic inspection)
    #
    # WHY exceptions carry structured data:
    #   You need machine-readable information to make decisions (retry?
    #   log? re-raise?) and human-readable information for diagnostics.

    print("\n--- 2.4  Exception Object Anatomy ---")

    try:
        int("not_a_number")
    except ValueError as e:
        print(f"  str(e)           = '{str(e)}'")
        print(f"  e.args           = {e.args}")
        print(f"  type(e).__name__ = '{type(e).__name__}'")
        print(f"  isinstance check = {isinstance(e, (ValueError, TypeError))}")

    # -------------------------------------------------------------------------
    # 2.5  THE else CLAUSE — "only if no exception was raised"
    # -------------------------------------------------------------------------
    #
    # try:
    #     risky()
    # except Error:
    #     handle()
    # else:
    #     success()   ← runs ONLY if try completed without raising
    #
    # WHY else exists (it's not redundant with code after try):
    #   Putting success code INSIDE try means it's also guarded by the except
    #   clause — a bug in success() could be silently swallowed. The else block
    #   is guarded ONLY by exceptions that escape it (propagate up), not by
    #   the except clauses above it.
    #
    # >> COMMON MISCONCEPTION: else is just "code after the try block"
    #    REALITY: Code after the whole try-except runs regardless of exceptions
    #             (unless there's a re-raise). The else body runs ONLY without
    #             an exception, and its own exceptions are NOT caught by the
    #             except clauses in the same try statement.

    print("\n--- 2.5  The else Clause ---")

    def fetch_user(user_id):
        """Simulates a DB lookup."""
        if user_id <= 0:
            raise ValueError("user_id must be positive")
        return {"id": user_id, "name": "Alice"}

    def display_user(user_id):
        try:
            user = fetch_user(user_id)
        except ValueError as e:
            # Handles fetch failure only
            print(f"  [except] Fetch failed: {e}")
        else:
            # Only runs when fetch SUCCEEDED; exceptions here propagate out
            print(f"  [else]   Successfully fetched: {user['name']}")

    display_user(1)    # → else runs
    display_user(-1)   # → except runs, else skipped

    # -------------------------------------------------------------------------
    # 2.6  THE finally CLAUSE — unconditional cleanup
    # -------------------------------------------------------------------------
    #
    # finally runs NO MATTER WHAT:
    #   - Exception raised and caught       ✓ finally runs
    #   - Exception raised and NOT caught   ✓ finally runs (then re-raises)
    #   - No exception                      ✓ finally runs
    #   - return inside try                 ✓ finally runs (before returning)
    #   - sys.exit() called                 ✓ finally runs
    #
    # WHY this guarantee is valuable:
    #   Resources (files, sockets, locks) must be released even when things go
    #   wrong. finally ensures cleanup code always executes without requiring
    #   you to duplicate it in every code path.
    #
    # >> COMMON MISCONCEPTION: "finally only runs when an exception happens"
    #    REALITY: finally ALWAYS runs — it's a guarantee, not a condition.

    print("\n--- 2.6  The finally Clause ---")

    def process_with_cleanup(data, should_fail=False):
        resource = "opened"
        print(f"  Resource: {resource}")
        try:
            if should_fail:
                raise RuntimeError("Simulated failure")
            result = data.upper()
            return result       # finally still runs before this return completes
        except RuntimeError as e:
            print(f"  [except] Handled error: {e}")
            return None
        finally:
            # This runs regardless of whether we returned, raised, or completed
            resource = "closed"
            print(f"  [finally] Resource: {resource} — cleanup guaranteed")

    print("\n  Case 1 — no exception:")
    print(f"  result = {process_with_cleanup('hello')}")

    print("\n  Case 2 — exception caught:")
    print(f"  result = {process_with_cleanup('hello', should_fail=True)}")

    # Demonstrate: finally runs even when exception is NOT caught
    print("\n  Case 3 — exception NOT caught (finally still runs):")
    try:
        try:
            raise ValueError("uncaught inside")
        finally:
            print("  [finally] Runs before the ValueError propagates up")
    except ValueError:
        print("  [outer except] Caught after finally ran")

    # >> COMMON MISCONCEPTION: "return in finally overrides try's return"
    #    This is TRUE and is an anti-pattern — avoid return in finally.
    print("\n  >> NOTE: A 'return' inside finally OVERRIDES 'return' in try.")
    print("     This suppresses exceptions too. It's an anti-pattern — avoid it.")


# =============================================================================
# SECTION 3: ADVANCED CONCEPTS
# =============================================================================

def section3_advanced_concepts():
    print("\n" + "="*70)
    print("SECTION 3: ADVANCED CONCEPTS")
    print("="*70)

    # -------------------------------------------------------------------------
    # 3.1  EXCEPTION CHAINING — raise ... from ...
    # -------------------------------------------------------------------------
    #
    # When you catch one exception and raise a different one, Python
    # automatically links them via the __context__ attribute. This is
    # "implicit chaining" — Python records "during handling of X, Y occurred".
    #
    # EXPLICIT chaining: `raise NewError("...") from original`
    #   - Sets __cause__ on the new exception
    #   - Prints "The above exception was the direct cause of..."
    #   - Communicates INTENTIONAL wrapping: "X caused Y"
    #
    # SUPPRESSING context: `raise NewError("...") from None`
    #   - Clears __context__ and __cause__
    #   - Hides the original exception from the traceback
    #   - Use when the original is an implementation detail the caller shouldn't see
    #
    # WHY chaining matters for debugging:
    #   Without chaining, the root cause is lost. With chaining, the full causal
    #   chain is preserved in the traceback — invaluable for diagnosis.

    print("\n--- 3.1  Exception Chaining ---")

    class DatabaseError(Exception):
        """High-level abstraction error."""
        pass

    def fetch_from_db(query):
        try:
            # Simulate a low-level driver error
            raise ConnectionError("socket timed out on port 5432")
        except ConnectionError as e:
            # Explicit chaining: we INTENTIONALLY wrap the low-level error
            # The caller gets a clean DatabaseError but the cause is preserved
            raise DatabaseError(f"Query failed: '{query}'") from e

    def fetch_from_db_suppressed(query):
        try:
            raise ConnectionError("socket timed out on port 5432")
        except ConnectionError:
            # Suppress: the ConnectionError is an internal impl detail
            # Caller sees only DatabaseError, no mention of ConnectionError
            raise DatabaseError(f"Query failed: '{query}'") from None

    print("\n  Explicit chaining (raise X from Y):")
    try:
        fetch_from_db("SELECT * FROM users")
    except DatabaseError as e:
        print(f"  Caught: {e}")
        print(f"  __cause__  = {e.__cause__}")      # ConnectionError instance
        print(f"  __context__ = {e.__context__}")   # same, since cause sets context

    print("\n  Suppressed context (raise X from None):")
    try:
        fetch_from_db_suppressed("SELECT * FROM users")
    except DatabaseError as e:
        print(f"  Caught: {e}")
        print(f"  __cause__  = {e.__cause__}")      # None — suppressed
        print(f"  __context__ = {e.__context__}")   # None — suppressed

    # -------------------------------------------------------------------------
    # 3.2  CUSTOM EXCEPTION CLASSES
    # -------------------------------------------------------------------------
    #
    # WHEN to create custom exceptions:
    #   1. You need callers to handle your errors distinctly from built-ins
    #   2. You want to attach domain-specific data to the exception
    #   3. You're building a library and want a clean public error API
    #
    # WHEN NOT to create custom exceptions:
    #   - When a built-in (ValueError, TypeError, etc.) is already semantically
    #     correct — don't wrap it unnecessarily
    #
    # DESIGN PRINCIPLES:
    #   - Subclass from Exception (not BaseException)
    #   - Create a base class for your module/library, then specializations
    #   - Keep the hierarchy shallow — 2-3 levels is usually enough
    #   - Attach relevant context as attributes, not just message strings

    print("\n--- 3.2  Custom Exception Classes ---")

    # A well-designed custom exception hierarchy for a config system:
    class ConfigError(Exception):
        """Base for all config-related errors. Callers can catch this."""
        pass

    class MissingKeyError(ConfigError):
        """A required key is absent from the config."""
        def __init__(self, key, source=None):
            self.key = key
            self.source = source
            super().__init__(
                f"Required key '{key}' missing"
                + (f" in {source}" if source else "")
            )

    class InvalidValueError(ConfigError):
        """A key exists but its value is semantically invalid."""
        def __init__(self, key, value, reason):
            self.key = key
            self.value = value
            self.reason = reason
            super().__init__(f"Invalid value for '{key}': {value!r} — {reason}")

    # Demonstrate usage:
    def load_port(config):
        if "port" not in config:
            raise MissingKeyError("port", source="server.yaml")
        port = config["port"]
        if not isinstance(port, int) or not (1 <= port <= 65535):
            raise InvalidValueError("port", port, "must be integer 1-65535")
        return port

    for test_config in [{"port": 8080}, {"port": 99999}, {}]:
        try:
            p = load_port(test_config)
            print(f"  Port loaded: {p}")
        except MissingKeyError as e:
            # Structured access to domain data
            print(f"  MissingKeyError: {e} (key={e.key}, source={e.source})")
        except InvalidValueError as e:
            print(f"  InvalidValueError: {e} (bad_value={e.value!r})")

    # -------------------------------------------------------------------------
    # 3.3  CONTEXT MANAGERS AND EXCEPTION HANDLING
    # -------------------------------------------------------------------------
    #
    # A context manager is an object that defines __enter__ and __exit__.
    # The `with` statement calls __enter__ on entry and __exit__ on exit —
    # even if an exception is raised inside the block.
    #
    # HOW __exit__ relates to exception handling:
    #   def __exit__(self, exc_type, exc_val, exc_tb):
    #       # exc_type/exc_val/exc_tb are None if no exception occurred
    #       # Return True to SUPPRESS the exception
    #       # Return False/None to let it PROPAGATE
    #
    # WHY context managers are superior to manual try/finally:
    #   - Cleanup logic is encapsulated in one place
    #   - The with block is cleaner to read — intent is explicit
    #   - The context manager can be reused across the codebase
    #   - No risk of forgetting the finally

    print("\n--- 3.3  Context Managers ---")

    # Class-based context manager:
    class ManagedResource:
        def __init__(self, name):
            self.name = name

        def __enter__(self):
            print(f"  [__enter__] Acquiring resource: {self.name}")
            return self  # yielded to `as` target

        def __exit__(self, exc_type, exc_val, exc_tb):
            print(f"  [__exit__]  Releasing resource: {self.name}")
            if exc_type is not None:
                print(f"  [__exit__]  Exception during use: {exc_type.__name__}: {exc_val}")
            return False  # do not suppress — let exception propagate

        def use(self):
            print(f"  [use]       Using resource: {self.name}")

    print("\n  Normal usage (no exception):")
    with ManagedResource("conn-1") as r:
        r.use()

    print("\n  Usage with exception (cleanup still happens):")
    try:
        with ManagedResource("conn-2") as r:
            r.use()
            raise ValueError("Something went wrong mid-use")
    except ValueError:
        print("  [outer] Caught ValueError after resource was released")

    # contextlib.contextmanager — the generator shorthand:
    print("\n  Using @contextlib.contextmanager (generator form):")

    @contextlib.contextmanager
    def managed_step(step_name):
        """
        The code before `yield` is __enter__.
        The code after `yield` (in finally) is __exit__.
        The value after yield is what `as` receives.
        """
        print(f"  [start] {step_name}")
        try:
            yield step_name            # control passes to the with block here
        except Exception as e:
            print(f"  [error] {step_name} failed: {e}")
            raise                      # re-raise so the caller sees it
        finally:
            print(f"  [end]   {step_name} complete")

    with managed_step("data validation") as step:
        print(f"  [body]  Running step: {step}")

    # -------------------------------------------------------------------------
    # 3.4  ANTI-PATTERNS — what NOT to do
    # -------------------------------------------------------------------------
    #
    # Understanding anti-patterns is as important as knowing correct usage.
    # Bad exception handling is often WORSE than no handling at all because
    # it hides failures and makes debugging nearly impossible.

    print("\n--- 3.4  Anti-Patterns ---")

    print("""
  ANTI-PATTERN 1: Bare except (without a type)
  ─────────────────────────────────────────────
  BAD:
      try:
          do_something()
      except:           ← catches SystemExit, KeyboardInterrupt, EVERYTHING
          pass

  WHY IT'S BAD:
      - Swallows Ctrl+C (KeyboardInterrupt) — user can't stop the program
      - Swallows sys.exit() (SystemExit) — process refuses to terminate
      - Hides programmer errors (NameError, AttributeError) silently
      - Makes debugging nearly impossible — errors vanish without a trace

  FIX: Always name the exception type. At minimum use `except Exception:`
  ─────────────────────────────────────────────""")

    print("""
  ANTI-PATTERN 2: Silent swallowing (except + pass)
  ─────────────────────────────────────────────────
  BAD:
      try:
          result = complex_calculation()
      except Exception:
          pass              ← error is silently ignored

  WHY IT'S BAD:
      - `result` is never assigned; code using it will fail elsewhere
      - The real error location is lost — you debug symptoms, not causes
      - A future code change that adds a new error type is silently ignored

  FIX: Log the error, re-raise, or handle it meaningfully.
      except Exception as e:
          logger.exception("Calculation failed")
          raise             ← or return a safe default
  ─────────────────────────────────────────────""")

    print("""
  ANTI-PATTERN 3: Losing exception context (raise without from)
  ─────────────────────────────────────────────────────────────
  BAD:
      except SomeError:
          raise DifferentError("Something failed")   ← __context__ implicit
                                                       but intent is unclear

  BETTER:
      except SomeError as e:
          raise DifferentError("Something failed") from e   ← explicit cause

  WHY IT MATTERS:
      Explicit chaining makes the traceback clearer and communicates intent:
      "DifferentError was directly caused by SomeError."
  ─────────────────────────────────────────────""")

    print("""
  ANTI-PATTERN 4: Using exceptions for control flow in hot loops
  ──────────────────────────────────────────────────────────────
  BAD (in performance-sensitive code):
      results = []
      for item in huge_list:
          try:
              results.append(process(item))    ← exception as branch
          except SpecificError:
              results.append(default_value)    ← this is fine occasionally...

  WHY IT CAN BE PROBLEMATIC:
      Exception construction + stack unwinding has overhead. In a tight loop
      over millions of items where "failure" is the common case, an if-check
      (LBYL: Look Before You Leap) is faster than exception handling (EAFP).

  NOTE: Python culture generally prefers EAFP over LBYL for correctness
  and readability. Only reconsider for measured performance bottlenecks.
  ─────────────────────────────────────────────""")


# =============================================================================
# SECTION 4: REAL-WORLD APPLICATION PATTERNS
# =============================================================================

def section4_real_world_patterns():
    print("\n" + "="*70)
    print("SECTION 4: REAL-WORLD APPLICATION PATTERNS")
    print("="*70)

    # -------------------------------------------------------------------------
    # 4.1  RESOURCE MANAGEMENT — file operations
    # -------------------------------------------------------------------------
    #
    # Files are the canonical resource management example. They must be closed
    # after use or the OS leaks file descriptors.
    #
    # Three progressively better approaches:

    print("\n--- 4.1  Resource Management (File Operations) ---")

    import tempfile
    import os

    # Create a temp file for demonstration
    tmp = tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False)
    tmp.write("line1\nline2\nline3\n")
    tmp.close()
    tmp_path = tmp.name

    print("\n  Approach A — No handling (BAD): if open() fails, file leaks")
    print("  (not demonstrated — it's just `f = open(path)`)")

    print("\n  Approach B — Manual try/finally (CORRECT but verbose):")
    f = None
    try:
        f = open(tmp_path, "r")
        content = f.read()
        print(f"  Read {len(content)} chars successfully")
    except FileNotFoundError as e:
        print(f"  File not found: {e}")
    except PermissionError as e:
        print(f"  Permission denied: {e}")
    finally:
        if f is not None:
            f.close()               # guaranteed — even if read() raised
            print("  File closed in finally")

    print("\n  Approach C — with statement (BEST: idiomatic, safe, concise):")
    try:
        with open(tmp_path, "r") as f:
            content = f.read()
            # f.close() is called automatically by __exit__ regardless of errors
        print(f"  Read {len(content)} chars; file closed automatically")
    except FileNotFoundError as e:
        print(f"  File not found: {e}")

    os.unlink(tmp_path)  # cleanup temp file

    # WHY `with` is strictly better than try/finally for resources:
    # 1. The cleanup is defined once, at the resource definition site
    # 2. Impossible to forget the close — it's structural, not procedural
    # 3. The intent ("use this resource for this block") is explicit

    # -------------------------------------------------------------------------
    # 4.2  API ERROR HANDLING — retry with backoff
    # -------------------------------------------------------------------------
    #
    # Network failures are often TRANSIENT (brief, will self-resolve) vs.
    # PERMANENT (configuration error, resource does not exist).
    #
    # Strategy:
    #   - Transient errors (timeout, 503): retry with exponential backoff
    #   - Permanent errors (404, 401): fail immediately — retrying wastes time
    #
    # IMPORTANT: Always set a max retry limit. Infinite retries can
    # cause thundering-herd problems in distributed systems.

    print("\n--- 4.2  API Error Handling — Retry with Backoff ---")

    class TransientError(Exception):
        """Temporary failure — safe to retry."""
        pass

    class PermanentError(Exception):
        """Unrecoverable failure — do not retry."""
        pass

    def api_call_mock(attempt):
        """Simulates: fails transiently twice, succeeds on third attempt."""
        if attempt < 3:
            raise TransientError(f"Server busy (attempt {attempt})")
        return {"status": "ok", "data": "result payload"}

    def call_with_retry(func, max_retries=3, base_delay=0.05):
        """
        Retry wrapper implementing exponential backoff.
        WHY exponential backoff: avoids hammering a struggling service,
        gives it progressively more time to recover.
        """
        last_error = None
        for attempt in range(1, max_retries + 1):
            try:
                return func(attempt)
            except TransientError as e:
                last_error = e
                if attempt == max_retries:
                    break
                delay = base_delay * (2 ** (attempt - 1))   # 0.05, 0.1, 0.2...
                print(f"  Attempt {attempt} failed ({e}). Retrying in {delay:.2f}s...")
                time.sleep(delay)
            except PermanentError as e:
                # Do NOT retry — fail immediately with the original cause
                raise RuntimeError("Unrecoverable API error") from e

        raise RuntimeError(f"API failed after {max_retries} attempts") from last_error

    try:
        result = call_with_retry(api_call_mock)
        print(f"  Success: {result}")
    except RuntimeError as e:
        print(f"  All retries exhausted: {e}")

    # -------------------------------------------------------------------------
    # 4.3  LOGGING EXCEPTION INFORMATION
    # -------------------------------------------------------------------------
    #
    # Python's logging module has dedicated support for exceptions:
    #
    #   logging.error(msg)          — logs message at ERROR level; NO traceback
    #   logging.exception(msg)      — logs at ERROR level WITH full traceback
    #   logging.error(msg, exc_info=True)  — same as exception()
    #
    # WHY logging.exception() is the right default for caught exceptions:
    #   The message alone is rarely enough to diagnose the problem.
    #   The traceback shows WHERE it failed, not just WHAT failed.
    #   Without the traceback, you often need to reproduce the bug to debug it.

    print("\n--- 4.3  Logging Exception Information ---")

    log = logging.getLogger("tutorial.section4")

    def process_record_logged(record):
        try:
            value = int(record["value"])
            return value * 2
        except (KeyError, ValueError) as e:
            # logging.exception() automatically captures the current exception
            # including its full traceback — no need to pass `e` explicitly
            log.exception("Failed to process record: %r", record)
            return None

    result = process_record_logged({"value": "not_a_number"})
    print(f"  Result with logging: {result}")
    print("  (See log output above — traceback included via log.exception)")

    # -------------------------------------------------------------------------
    # 4.4  FAIL-FAST vs. GRACEFUL DEGRADATION
    # -------------------------------------------------------------------------
    #
    # Two philosophies, each appropriate in different contexts:
    #
    # FAIL-FAST:
    #   Raise immediately when something is wrong. Do not attempt to continue.
    #   Best for: data pipelines, batch processing, startup validation,
    #             developer-facing code, situations where continuing with
    #             bad state could corrupt data or produce wrong results.
    #
    # GRACEFUL DEGRADATION:
    #   Handle errors and continue with reduced functionality.
    #   Best for: user-facing applications, multi-step processes where
    #             partial success is valuable, non-critical features.
    #
    # The key question: "Is partial completion better or worse than stopping?"

    print("\n--- 4.4  Fail-Fast vs. Graceful Degradation ---")

    # FAIL-FAST: a data pipeline — bad data should stop everything
    def process_pipeline_fail_fast(records):
        """
        If ANY record is invalid, the whole pipeline fails.
        WHY: We'd rather catch data quality issues early than produce
        a report with silently wrong numbers.
        """
        results = []
        for i, record in enumerate(records):
            # Raises immediately on bad data — no swallowing
            value = int(record)    # ValueError propagates up to caller
            results.append(value * 2)
        return results

    print("\n  Fail-Fast pipeline:")
    try:
        output = process_pipeline_fail_fast(["10", "20", "bad", "40"])
    except ValueError as e:
        print(f"  Pipeline aborted on first bad record: {e}")

    # GRACEFUL DEGRADATION: a UI feature — skip bad items, show the rest
    def process_pipeline_graceful(records):
        """
        Skip invalid records, process the rest.
        WHY: In a dashboard, showing 3 out of 4 charts is better than
        showing none. Report what was skipped so users can investigate.
        """
        results = []
        errors = []
        for i, record in enumerate(records):
            try:
                results.append(int(record) * 2)
            except ValueError as e:
                errors.append((i, str(e)))    # log, don't raise
        return results, errors

    print("\n  Graceful Degradation pipeline:")
    output, errors = process_pipeline_graceful(["10", "20", "bad", "40"])
    print(f"  Processed successfully: {output}")
    print(f"  Skipped with errors:    {errors}")


# =============================================================================
# SECTION 5: PRACTICE EXERCISES
# =============================================================================
#
# These exercises test CONCEPTUAL understanding, not syntax recall.
# Approach hints are provided — try the exercise yourself before reading them.
#
# NOTE: These exercises are read-and-implement. The exercise functions
#       below contain BROKEN or INCOMPLETE code for you to fix/extend.
#       Run the section to see current (incorrect) behavior, then fix it.
# =============================================================================

def section5_practice_exercises():
    print("\n" + "="*70)
    print("SECTION 5: PRACTICE EXERCISES")
    print("="*70)

    # =========================================================================
    # EXERCISE 1: Analysis — Which exception strategy is most appropriate?
    # =========================================================================
    #
    # PROBLEM:
    #   Below are four implementations of read_config(). Each handles errors
    #   differently. One is clearly best; two have subtle or serious problems;
    #   one is situationally acceptable.
    #
    # TASK:
    #   1. Read all four versions.
    #   2. Identify which is best, which are acceptable, and which are wrong.
    #   3. Write a comment explaining WHY for each version.
    #
    # CONCEPT TESTED: Understanding exception granularity, silent failure,
    #                 and when to catch vs. propagate.
    # =========================================================================

    print("\n--- EXERCISE 1: Analysis ---")
    print("  Task: Identify which read_config() version is best and WHY.")
    print("  (Read the code, add your reasoning in the comments below)")
    print()

    import json

    def read_config_v1(filepath):
        """Version 1."""
        try:
            with open(filepath) as f:
                return json.load(f)
        except:                        # bare except
            return {}

    def read_config_v2(filepath):
        """Version 2."""
        with open(filepath) as f:
            return json.load(f)
        # No exception handling at all

    def read_config_v3(filepath):
        """Version 3."""
        try:
            with open(filepath) as f:
                return json.load(f)
        except FileNotFoundError:
            return {}                  # missing file → use defaults (intentional)
        except json.JSONDecodeError as e:
            raise ValueError(f"Config file is malformed: {filepath}") from e

    def read_config_v4(filepath):
        """Version 4."""
        try:
            with open(filepath) as f:
                return json.load(f)
        except Exception as e:
            print(f"Warning: {e}")
            return {}

    # YOUR ANALYSIS (add your comments here):
    #
    # v1: ??? — What's wrong? Is the behavior correct?
    # v2: ??? — When is this acceptable? When is it dangerous?
    # v3: ??? — Why is this good or bad?
    # v4: ??? — What problem does this solve compared to v1? What remains?

    # APPROACH HINTS (read only after attempting):
    print("  APPROACH HINTS:")
    print("  - Ask: 'What happens if the caller depends on return value?'")
    print("  - Ask: 'Can the caller distinguish missing file from malformed file?'")
    print("  - Ask: 'What does a bare except catch that except Exception misses?'")
    print("  - Ask: 'Is a missing config file always a non-fatal condition?'")
    print("  - Consider: v3 distinguishes EXPECTED failures from UNEXPECTED ones")

    # ANSWER FRAMEWORK:
    # v1 PROBLEM: Bare except swallows KeyboardInterrupt, hides programmer bugs
    # v2 ACCEPTABLE: When caller should handle errors (library code); not for app code
    # v3 BEST: Distinguishes expected (missing file) from unexpected (bad format)
    # v4 IMPROVEMENT over v1 (won't catch SystemExit), but still swallows all Exceptions

    # =========================================================================
    # EXERCISE 2: Debug — Find the hidden bug masked by bad exception handling
    # =========================================================================
    #
    # PROBLEM:
    #   process_records() is supposed to double every number in the list and
    #   return the results. It always returns an empty list instead.
    #   The exception handling is masking the real bug.
    #
    # TASK:
    #   1. Run the function as-is and observe the output.
    #   2. Fix the exception handling to reveal the real bug.
    #   3. Fix the real bug.
    #   4. Implement proper exception handling.
    #
    # CONCEPT TESTED: How silent exception swallowing hides logic errors.
    # =========================================================================

    print("\n--- EXERCISE 2: Debug ---")
    print("  Task: Fix process_records() — it always returns []")
    print()

    def process_records_broken(records):
        """BROKEN: Always returns empty list. WHY?"""
        results = []
        for record in records:
            try:
                # BUG HIDDEN HERE — can you spot it without removing the except?
                value = int(record["amount"])
                resuts.append(value * 2)   # NameError: 'resuts' is not defined
            except Exception:
                pass                       # silently swallows the NameError each iteration
        return results

    # Current broken behavior:
    test_records = [{"amount": "10"}, {"amount": "20"}, {"amount": "30"}]
    output = process_records_broken(test_records)
    print(f"  Broken result: {output}")   # [] — wrong, should be [20, 40, 60]

    # APPROACH HINTS:
    print("  APPROACH HINTS:")
    print("  - Remove or narrow the except clause to reveal the hidden error")
    print("  - What specific error type should this function actually handle?")
    print("  - `except Exception: pass` is the most dangerous pattern — why?")
    print("  - After revealing the bug: what's the typo, and where is it?")

    # FIXED VERSION (for reference — try implementing before reading):
    def process_records_fixed(records):
        """FIXED: Only catches expected errors; logic bug is now visible."""
        results = []
        for record in records:
            try:
                value = int(record["amount"])
                results.append(value * 2)           # fixed: results not resuts
            except (KeyError, ValueError) as e:
                # Catch only EXPECTED errors: missing key or bad number
                print(f"  [skip] Bad record {record}: {e}")
        return results

    output = process_records_fixed(test_records)
    print(f"  Fixed result:  {output}")   # [20, 40, 60]

    # =========================================================================
    # EXERCISE 3: Design — Custom exception hierarchy for file validation
    # =========================================================================
    #
    # PROBLEM:
    #   You're building a CSV file validator. Files can fail in several ways:
    #     - Required header columns are missing
    #     - A field value is in the wrong format (e.g., "abc" for an integer)
    #     - A numeric value is out of the allowed range (e.g., age=-5)
    #     - The file encoding is wrong (not UTF-8)
    #
    # TASK:
    #   Design and implement a custom exception hierarchy, then write a
    #   validate_csv_row() function that raises the right exception type.
    #
    # CONCEPT TESTED: Exception hierarchy design, structured error data.
    # =========================================================================

    print("\n--- EXERCISE 3: Design Custom Exception Hierarchy ---")
    print("  Task: Implement the hierarchy sketch below and wire it up.")
    print()

    # SCAFFOLD — fill in the TODOs:

    class ValidationError(Exception):
        """Base for all CSV validation errors. Callers can catch this."""
        def __init__(self, message, row_number=None):
            self.row_number = row_number
            super().__init__(
                f"Row {row_number}: {message}" if row_number else message
            )

    class MissingHeaderError(ValidationError):
        """TODO: A required column header is absent."""
        def __init__(self, column_name, row_number=None):
            self.column_name = column_name
            super().__init__(f"Missing required header: '{column_name}'", row_number)

    class InvalidFormatError(ValidationError):
        """TODO: A value cannot be parsed as the required type."""
        def __init__(self, column, value, expected_type, row_number=None):
            self.column = column
            self.value = value
            self.expected_type = expected_type
            super().__init__(
                f"Column '{column}': expected {expected_type}, got {value!r}",
                row_number
            )

    class OutOfRangeError(ValidationError):
        """TODO: A numeric value falls outside allowed bounds."""
        def __init__(self, column, value, min_val, max_val, row_number=None):
            self.column = column
            self.value = value
            super().__init__(
                f"Column '{column}': {value} is not in range [{min_val}, {max_val}]",
                row_number
            )

    def validate_csv_row(row, row_number, required_headers):
        """
        TODO: Validate a single CSV row dict.
        Should raise the appropriate exception type for each failure mode.
        """
        for header in required_headers:
            if header not in row:
                raise MissingHeaderError(header, row_number)

        # Validate 'age' as integer in range [0, 120]
        if "age" in row:
            try:
                age = int(row["age"])
            except ValueError:
                raise InvalidFormatError("age", row["age"], "int", row_number)
            if not (0 <= age <= 120):
                raise OutOfRangeError("age", age, 0, 120, row_number)

        return True

    # Test the hierarchy:
    test_cases = [
        ({"name": "Alice", "age": "30"}, ["name", "age"], "valid row"),
        ({"name": "Bob"},               ["name", "age"], "missing header"),
        ({"name": "Carol", "age": "x"}, ["name", "age"], "bad format"),
        ({"name": "Dave", "age": "-1"}, ["name", "age"], "out of range"),
    ]
    for row, headers, label in test_cases:
        try:
            validate_csv_row(row, row_number=1, required_headers=headers)
            print(f"  [{label}] Valid")
        except ValidationError as e:
            # Any subclass is caught here — demonstrates hierarchy utility
            print(f"  [{label}] {type(e).__name__}: {e}")

    print("\n  APPROACH HINTS:")
    print("  - Why does catching ValidationError (base) catch all subclasses?")
    print("  - Add an EncodingError subclass — where in the hierarchy should it go?")
    print("  - Add a method to ValidationError that formats all errors as a report")

    # =========================================================================
    # EXERCISE 4: Resource Cleanup — Context manager with __enter__/__exit__
    # =========================================================================
    #
    # PROBLEM:
    #   MockDB below is a database-like class. Operations can fail. The caller
    #   must ensure disconnect() is ALWAYS called, even on failure. Currently
    #   this is left to the caller — implement it as a context manager.
    #
    # TASK:
    #   1. Add __enter__ and __exit__ methods to MockDB.
    #   2. __exit__ should: call disconnect(), then return False (propagate errors).
    #   3. Write a function that uses `with MockDB(...) as db:` and test both
    #      success and failure paths.
    #
    # CONCEPT TESTED: Context manager protocol, resource lifetime guarantees.
    # =========================================================================

    print("\n--- EXERCISE 4: Implement __enter__ and __exit__ ---")
    print("  Task: Make MockDB a context manager so disconnect() is guaranteed.")
    print()

    class MockDB:
        """Simulates a database connection."""

        def __init__(self, host):
            self.host = host
            self.connected = False

        def connect(self):
            print(f"  [DB] Connecting to {self.host}...")
            self.connected = True

        def disconnect(self):
            if self.connected:
                print(f"  [DB] Disconnecting from {self.host}")
                self.connected = False

        def query(self, sql, fail=False):
            if not self.connected:
                raise RuntimeError("Not connected")
            if fail:
                raise RuntimeError(f"Query failed: {sql}")
            return [{"id": 1, "name": "Alice"}]

        # TODO: Implement __enter__ and __exit__ here
        def __enter__(self):
            self.connect()
            return self

        def __exit__(self, exc_type, exc_val, exc_tb):
            self.disconnect()
            # Return False: do not suppress exceptions
            return False

    # Test it:
    print("  Case 1 — successful query:")
    with MockDB("localhost:5432") as db:
        rows = db.query("SELECT * FROM users")
        print(f"  Result: {rows}")

    print("\n  Case 2 — query fails (disconnect still runs):")
    try:
        with MockDB("localhost:5432") as db:
            rows = db.query("SELECT * FROM users", fail=True)
    except RuntimeError as e:
        print(f"  [outer] Caught: {e}")
        print(f"  [outer] db.connected = {db.connected}")   # should be False

    print("\n  APPROACH HINTS:")
    print("  - __enter__ should call connect() and return self")
    print("  - __exit__ receives (exc_type, exc_val, exc_tb) — all None if no error")
    print("  - Return False from __exit__ to propagate exceptions; True to suppress")
    print("  - After `with` block, verify db.connected is False in both paths")

    # =========================================================================
    # EXERCISE 5: Refactor — Replace try/finally with contextlib.contextmanager
    # =========================================================================
    #
    # PROBLEM:
    #   The function below uses nested try/finally to manage two resources.
    #   It's correct but hard to read. Refactor using @contextlib.contextmanager
    #   to create two reusable context managers: managed_timer and managed_buffer.
    #
    # TASK:
    #   1. Create managed_timer(label) using @contextlib.contextmanager
    #      that prints start/end times and reports elapsed time.
    #   2. Create managed_buffer(max_size) that provides a list buffer
    #      and flushes/prints it on exit.
    #   3. Rewrite process_data_verbose() using `with` statements.
    #
    # CONCEPT TESTED: Using @contextlib.contextmanager to extract reusable
    #                 cleanup patterns, eliminating repeated try/finally.
    # =========================================================================

    print("\n--- EXERCISE 5: Refactor try/finally into Context Managers ---")
    print("  Task: Refactor process_data_verbose() using @contextlib.contextmanager")
    print()

    # ORIGINAL (verbose, hard to reuse):
    def process_data_verbose(data):
        """Original: manual try/finally for two resources."""
        start_time = time.time()
        buffer = []
        try:
            for item in data:
                buffer.append(item * 2)
            return buffer
        except Exception as e:
            print(f"  [error] Processing failed: {e}")
            raise
        finally:
            elapsed = time.time() - start_time
            print(f"  [timer] Elapsed: {elapsed*1000:.1f}ms")
            print(f"  [buffer] Flushing {len(buffer)} items: {buffer}")

    print("  Original verbose version:")
    result = process_data_verbose([1, 2, 3])
    print(f"  Result: {result}")

    # REFACTORED — using @contextlib.contextmanager (fill in the TODOs):
    @contextlib.contextmanager
    def managed_timer(label):
        """
        TODO: Context manager that times the enclosed block.
        Should print elapsed time in __exit__ equivalent (after yield).
        """
        start = time.time()
        print(f"  [timer] Starting: {label}")
        try:
            yield                  # control passes to the `with` block
        finally:
            elapsed = time.time() - start
            print(f"  [timer] '{label}' took {elapsed*1000:.1f}ms")

    @contextlib.contextmanager
    def managed_buffer(label):
        """
        TODO: Context manager that provides a buffer list.
        Should print buffer contents on exit (success or failure).
        """
        buf = []
        try:
            yield buf              # caller receives the list via `as`
        finally:
            print(f"  [buffer] '{label}' flushed {len(buf)} items: {buf}")

    def process_data_refactored(data):
        """REFACTORED: clean, reusable context managers."""
        with managed_timer("process_data"):
            with managed_buffer("results") as buffer:
                for item in data:
                    buffer.append(item * 2)
                return buffer[:]   # return a copy before buffer is flushed

    print("\n  Refactored version:")
    result = process_data_refactored([1, 2, 3])
    print(f"  Result: {result}")

    print("\n  APPROACH HINTS:")
    print("  - @contextlib.contextmanager turns a generator into a context manager")
    print("  - Code before yield = __enter__; code after yield (in finally) = __exit__")
    print("  - `yield value` makes `value` available as the `as` target")
    print("  - Wrapping yield in try/finally ensures cleanup even on exception")
    print("  - Notice how the refactored version has zero explicit try/finally")


# =============================================================================
# ENTRY POINT
# =============================================================================

if __name__ == "__main__":
    print("="*70)
    print("  PYTHON EXCEPTION HANDLING: A CONCEPTUAL TUTORIAL")
    print("  Generation-Then-Comprehension Method")
    print("="*70)
    print("\nEach section can be run independently.")
    print("Sections build on each other — reading in order is recommended.\n")

    # Run all sections in sequence.
    # To focus on a single section, comment out the others.
    section1_conceptual_foundation()
    section2_core_mechanics()
    section3_advanced_concepts()
    section4_real_world_patterns()
    section5_practice_exercises()

    print("\n" + "="*70)
    print("  Tutorial complete.")
    print("  Key takeaways:")
    print("  1. Exceptions decouple error detection from error handling")
    print("  2. Always catch the MOST SPECIFIC exception type you can")
    print("  3. Never silently swallow exceptions (except Exception: pass)")
    print("  4. Use 'with' statements for any resource that needs cleanup")
    print("  5. Chain exceptions (raise X from Y) to preserve causal history")
    print("  6. Design custom exception hierarchies for domain clarity")
    print("="*70)
