# Test Report -- Event Ticket Booking System

## 1. Backend Testing

**Testing framework:** Pytest\
**Backend framework:** FastAPI\
**Database:** SQLite\
**Python version:** 3.11.0\
**Pytest version:** 9.2.0

### Command executed

``` powershell
python -m pytest -v
```

### Test results

  Metric               Result
  ------------------ --------
  Total test cases         80
  Passed                   80
  Failed                    0
  Skipped                   0

**Result:** All 80 backend test cases passed successfully.

### Test modules

  -----------------------------------------------------------------------
  Test file                           Testing area
  ----------------------------------- -----------------------------------
  `test_auth.py`                      User registration, login and
                                      validation

  `test_bookings.py`                  Ticket booking functionality

  `test_cancel_booking.py`            Booking cancellation and related
                                      validations

  `test_database.py`                  Database configuration and
                                      persistence

  `test_dependencies.py`              Authentication dependencies and
                                      admin authorization

  `test_events.py`                    Event CRUD, search, filtering,
                                      validation and seat management

  `test_my_bookings.py`               Booking history and ownership

  `test_security.py`                  JWT authentication and password
                                      hashing/verification
  -----------------------------------------------------------------------

### Warning

The test run reported one `StarletteDeprecationWarning` concerning the
use of `httpx` with `starlette.testclient`. This warning did not cause
any test failures.

------------------------------------------------------------------------

## 2. Frontend Production Build Verification

**Frontend framework:** React\
**Build tool:** Vite 8.4.2

### Command executed

``` powershell
npm run build
```

### Build results

-   Modules transformed: 22
-   Production build: Successful
-   Build time: 430 ms

### Generated production files

  File                                      Size   Gzip size
  ---------------------------------- ----------- -----------
  `dist/index.html`                      0.54 kB     0.34 kB
  `dist/assets/index-rB3b5XfH.css`      21.83 kB     5.05 kB
  `dist/assets/index-Rz6KrRXv.js`      238.66 kB    73.11 kB

**Result:** The frontend production build completed successfully without
build errors.

------------------------------------------------------------------------

## 3. Overall Verification Summary

  Verification                Result
  --------------------------- -----------------
  Backend test execution      80 tests passed
  Backend test failures       0
  Frontend production build   Successful
  Frontend build errors       0

**Final status:** All 80 backend tests passed, and the frontend
production build completed successfully.
