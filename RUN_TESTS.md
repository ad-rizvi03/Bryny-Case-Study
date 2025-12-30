# 🚀 START HERE - Commands to Run Your Tests

## Step 1: Open PowerShell

Open Windows PowerShell and run these commands in order:

### Step 1a: Navigate to Project
```powershell
cd c:\Users\S M ADNAN RIZVI\Desktop\Bynry\test-automation
```

### Step 1b: Create Virtual Environment
```powershell
python -m venv venv
```

### Step 1c: Activate Virtual Environment
```powershell
.\venv\Scripts\activate
```

After running this, you should see `(venv)` at the start of your command prompt.

---

## Step 2: Install Dependencies

```powershell
pip install -r requirements.txt
```

This will take 1-2 minutes. Wait for it to complete.

### Install Playwright Browsers
```powershell
playwright install chromium
```

This will download the Chromium browser (first time only, ~150MB).

---

## Step 3: Configure Your Environment

### Copy the Example Configuration
```powershell
copy .env.example .env
```

### Edit the Configuration File
```powershell
notepad .env
```

A text editor will open. Update these values:

```
WF_API_TOKEN=your_actual_api_token_here
WF_EMAIL_ADMIN=admin@company1.com
WF_EMAIL_ADMIN_C2=admin@company2.com
WF_PASSWORD=your_actual_password_here
```

**Important**: Get these values from your WorkFlow Pro account/team.

Save the file (Ctrl+S) and close it.

---

## Step 4: Run the Tests

### Option A: Run ALL Tests
```powershell
pytest tests/ -v
```

### Option B: Run Part 1 Only (Fixed Login Tests)
```powershell
pytest tests/ui/web/auth/ -v
```

### Option C: Run Part 3 Only (Integration Tests)
```powershell
pytest tests/integration/ -v
```

### Option D: Run with Visible Output
```powershell
pytest tests/ -v -s
```

---

## Expected Output

When tests run successfully, you'll see:
```
tests/ui/web/auth/test_login_fixed.py::TestUserLogin::test_user_login PASSED
tests/ui/web/auth/test_login_fixed.py::TestUserLogin::test_multi_tenant_access PASSED
tests/integration/test_project_creation_flow.py::TestProjectCreationFlow::test_project_creation_api_to_web_ui PASSED
...
======================== 8 passed in 15.23s ========================
```

---

## If Something Goes Wrong

### Error: "ModuleNotFoundError: No module named 'pytest'"
```powershell
pip install -r requirements.txt
```

### Error: "playwright: command not found"
```powershell
playwright install chromium
```

### Error: "401 Unauthorized" in tests
- Check your `WF_API_TOKEN` in `.env` file
- Verify the token is still valid
- Get a fresh token if needed

### Error: "Connection refused"
- Check `WF_API_BASE` in `.env` is correct
- Verify your network connectivity
- Check if the server is running

### Error: "Test timeout"
- Increase `WF_TIMEOUT` value in `.env` (try 30000 instead of 15000)
- Check your network speed

---

## Other Useful Commands

### Run a Specific Test
```powershell
pytest tests/ui/web/auth/test_login_fixed.py::TestUserLogin::test_user_login -v
```

### Run by Test Marker
```powershell
pytest -m integration -v       # Integration tests
pytest -m web -v              # Web UI tests
pytest -m multi_tenant -v     # Multi-tenant tests
```

### Stop on First Failure
```powershell
pytest tests/ -x -v
```

### Run Last Failed Tests
```powershell
pytest --lf -v
```

### Show Test Execution Time
```powershell
pytest tests/ -v --durations=10
```

### Generate HTML Report
```powershell
pytest tests/ --html=reports/report.html
```

---

## Quick Reference

| What | Command |
|------|---------|
| Setup | `pip install -r requirements.txt && playwright install chromium` |
| Run All Tests | `pytest tests/ -v` |
| Run Part 1 | `pytest tests/ui/web/auth/ -v` |
| Run Part 3 | `pytest tests/integration/ -v` |
| Run with Output | `pytest tests/ -v -s` |
| Check Logs | `type test_execution.log` |
| View Failures | `dir reports/failures/` |

---

## File Locations

- **Tests**: `tests/` directory
- **Configuration**: `.env` file
- **Logs**: `test_execution.log` file
- **Failure Screenshots**: `reports/failures/` directory
- **Documentation**: `README.md`, `QUICKSTART.md`

---

## What Each Test Does

### Part 1: test_user_login()
- Navigates to login page
- Fills credentials
- Waits for dashboard
- Verifies login successful

### Part 1: test_multi_tenant_access()
- Logs in as Company2 user
- Verifies Company2 projects load
- Ensures data isolation

### Part 3: test_project_creation_api_to_web_ui()
- Creates project via API
- Logs in to web UI
- Searches for project
- Opens project details
- Verifies display

### Part 3: test_tenant_isolation_project_hidden_from_other_tenant()
- Creates project in Company1
- Verifies visible to Company1
- Logs in as Company2
- Verifies project is hidden
- Ensures security

---

## Troubleshooting Flow

1. Did you create venv? → `python -m venv venv`
2. Did you activate venv? → `.\venv\Scripts\activate`
3. Did you install deps? → `pip install -r requirements.txt`
4. Did you install browsers? → `playwright install chromium`
5. Did you configure .env? → `notepad .env`
6. Are credentials correct? → Check WF_API_TOKEN, emails, password
7. Is the server running? → Check connectivity to WF_API_BASE
8. Still stuck? → Check `test_execution.log` for detailed errors

---

## Success Checklist

- [ ] PowerShell open
- [ ] Virtual environment created and activated
- [ ] Dependencies installed
- [ ] Playwright browsers installed
- [ ] `.env` file created with credentials
- [ ] Can run: `pytest tests/ -v` without errors
- [ ] Tests pass or show meaningful errors
- [ ] Can see logs in `test_execution.log`

---

## Next Steps After Tests Run

1. **If tests PASS** ✓
   - Great! Your framework is working
   - Read `README.md` for more features
   - Add your own tests following the pattern

2. **If tests FAIL** ✗
   - Check error messages carefully
   - Look at logs: `test_execution.log`
   - Review screenshots: `reports/failures/`
   - Verify `.env` configuration
   - Check network connectivity

3. **Ready to Integrate with CI/CD?**
   - Use environment variables instead of `.env`
   - Set: WF_API_TOKEN, WF_EMAIL_ADMIN, WF_PASSWORD
   - Run in CI pipeline with: `pytest tests/ -v`

---

## Getting Help

1. **Check logs**: `test_execution.log`
2. **Read docs**: `README.md` or `QUICKSTART.md`
3. **View screenshots**: `reports/failures/`
4. **Verify configuration**: `.env` file
5. **Check test code**: `tests/` directory

---

**You're ready to go! Start with:**

```powershell
cd c:\Users\S M ADNAN RIZVI\Desktop\Bynry\test-automation
.\venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
copy .env.example .env
notepad .env
# Add credentials, save, close
pytest tests/ -v
```

Good luck! 🎉
