#age: int
name: str
height: float


#age = "two" # this will be rejected
#age =12
def police_check(age: int) -> bool:  # function will return boolenaset the data type here so if wrong data type is
    # passed is checked earlier
    if age > 18:
        can_drive = True
    else:
        can_drive = False
    return can_drive


if police_check("two"):  # this will be rejected as wrong type
    print("You may pass")
else:
    print("Pay a fine")
