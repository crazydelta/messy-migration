# CHANGES.md

## Major issues identified
- SQL injection vulnerabilities due to f-string SQL interpolation.
- Plain-text password storage and verification.
- Inconsistent response formats, no HTTP status codes.
- Mixed concerns: routes, DB logic, and hashing all crammed in `app.py`.

## Changes made
- Reorganized code into `db.py`, `models.py`, `routes.py`, `app.py`, `init_db.py`.
- Switched all SQL queries to parameterized form to prevent injection.
- Introduced hashing with `werkzeug.security.generate_password_hash` and `check_password_hash`.
- Implemented input validation and error handling with appropriate HTTP response codes (400,404,201,200).
- Consistently use `jsonify()` for JSON API responses.
- Added proper teardown of DB connections.
- Wrote basic integration tests using `pytest` located in `tests/test_api.py`.

### Postman
- Provided a ready-to-use Postman collection for manual testing.


