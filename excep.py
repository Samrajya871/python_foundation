info = {
    "name":"ram",
    "age":"25"
}

try:
    print(info["phone_no"])
except KeyError:
    print("Not found")
except Exception:
    print("something went wrong")
finally:
    print("Thanks for using ")