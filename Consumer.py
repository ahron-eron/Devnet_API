import requests

BASE_URL = "http://127.0.0.1:5000"
RESOURCE = "standings"
ID_FIELD = "team_id"
GROUP_NUMBER = 2

FULL = {"team": "TEST-2", "wins": 3, "losses": 1}
MISSING = {"team": "TEST-2 missing", "wins": 3}
TEXT = {"team": "TEST-2 text", "wins": "abc", "losses": 1}
FORBIDDEN = {"team": "TEST-2 forbidden", "wins": -5, "losses": 1}
FULL_UPDATE = {"team": "TEST-2 updated", "wins": 5, "losses": 2}
ONE = {"wins": 6}

tests = [
    (1,  "GET /<resource>",                 "GET",    "",      None,        200),        "POST",   "",      FULL,        201),
    (5,  "POST all required fields", 
    (2,  "GET /<resource>/<valid id>",      "GET",    "/{id}", None,        200),
    (3,  "GET /<resource>/9999",            "GET",    "/9999", None,        404),
    (4,  "GET /<resource>/abc",             "GET",    "/abc",  None,        [404, 400]),
    (6,  "POST empty body {}",              "POST",   "",      {},          400),
    (7,  "POST missing one required field", "POST",   "",      MISSING,     400),
    (8,  "POST text in a number field",     "POST",   "",      TEXT,        400),
    (9,  "POST a value the spec forbids",   "POST",   "",      FORBIDDEN,   400),
    (10, "PUT <test id> with all fields",   "PUT",    "/{id}", FULL_UPDATE, 200),
    (11, "PUT /9999",                       "PUT",    "/9999", FULL_UPDATE, 404),
    (12, "PUT with only one field",         "PUT",    "/{id}", ONE,         400),
    (16, "DELETE <test id>",                "DELETE", "/{id}", None,        200),
    (17, "GET the same id again",           "GET",    "/{id}", None,        404),
    (18, "DELETE /9999",                    "DELETE", "/9999", None,        404),
    (19, "DELETE the same id twice",        "DELETE", "/{id}", None,        404),
]

test_id = 1
results = []

try:
    for number, name, method, path, body, expected in tests:
        r = requests.request(method, BASE_URL + "/" + RESOURCE + path.replace("{id}", str(test_id)), json=body)

        if number == 5:
            try:
                data = r.json()
                data = data.get("team", data)
                test_id = data[ID_FIELD]
            except Exception:
                print("Could not get the id from the POST response. Check ID_FIELD.")

        if type(expected) is list:
            passed = r.status_code in expected
        else:
            passed = r.status_code == expected
        results.append((number, name, expected, r.status_code, passed))
        print(str(number) + ". " + ("PASS" if passed else "FAIL") + " - " + name + " (expected " + str(expected) + ", got " + str(r.status_code) + ")")
except requests.exceptions.ConnectionError:
    print("Cannot connect to the API. Is it running? Check BASE_URL.")

results.sort()
report = "TEST RESULTS - Group " + str(GROUP_NUMBER) + " API\nNo. | Test | Expected | Actual | Result\n"
for number, name, expected, actual, passed in results:
    report += str(number) + " | " + name + " | " + str(expected) + " | " + str(actual) + " | " + ("PASS" if passed else "FAIL") + "\n"
report += "\nSUMMARY: " + str(sum(1 for x in results if x[4])) + " out of " + str(len(results)) + " tests passed\n"

print("\n" + report)
with open("test_results.txt", "w") as f:
    f.write(report)
