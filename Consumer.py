import requests

BASE_URL = "http://127.0.0.1:5000"

passed = 0
total = 0

try:
    # test 1 - get all devices
    r = requests.get(BASE_URL + "/devices")
    total += 1
    print("GET /devices ->", r.status_code)
    if r.status_code == 200:
        passed += 1

    # test 2 - get one device
    r = requests.get(BASE_URL + "/devices/2")
    total += 1
    print("GET /devices/2 ->", r.status_code, r.json())
    if r.status_code == 200:
        passed += 1

    # test 3 - add a device
    r = requests.post(BASE_URL + "/devices", json={"owner": "Room 5 - Juan"})
    total += 1
    print("POST /devices ->", r.status_code, r.json())
    if r.status_code == 201:
        passed += 1
    new_id = r.json()["device_id"]

    # test 4 - update the device we just added
    r = requests.put(BASE_URL + "/devices/" + str(new_id), json={"status": "connected"})
    total += 1
    print("PUT /devices/" + str(new_id), "->", r.status_code, r.json())
    if r.status_code == 200:
        passed += 1

    # test 5 - error case: device that does not exist
    r = requests.get(BASE_URL + "/devices/999")
    total += 1
    print("GET /devices/999 ->", r.status_code, r.json())
    if r.status_code == 404:
        passed += 1

    # test 6 - error case: no owner given
    r = requests.post(BASE_URL + "/devices", json={})
    total += 1
    print("POST /devices (no owner) ->", r.status_code, r.json())
    if r.status_code == 400:
        passed += 1

    # test 7 - delete the device
    r = requests.delete(BASE_URL + "/devices/" + str(new_id))
    total += 1
    print("DELETE /devices/" + str(new_id), "->", r.status_code, r.json())
    if r.status_code == 200:
        passed += 1

except requests.exceptions.ConnectionError:
    print("Cannot connect to the API. Is it running?")

print()
print("SUMMARY:", passed, "out of", total, "tests passed")
