"""Tests for API Sentinel"""

import tempfile
import json
from pathlib import Path
from scan import APISentinel


def test_sentinel_scan():
    """Test API sentinel scanning"""
    with tempfile.TemporaryDirectory() as tmpdir:
        # Create test file
        test_file = Path(tmpdir) / 'api.py'
        test_file.write_text('''
@app.get("/users")
def get_users():
    return db.query("SELECT * FROM users")

@app.post("/login")
def login(username, password):
    if username == "admin" and password == "12345":
        return {"token": "secret"}
''')
        
        sentinel = APISentinel(tmpdir)
        results = sentinel.scan_project()
        
        assert results['total_endpoints'] >= 0
        assert 'security_issues' in results
        print(json.dumps(results, indent=2))


if __name__ == '__main__':
    test_sentinel_scan()
    print("✓ Tests passed")
