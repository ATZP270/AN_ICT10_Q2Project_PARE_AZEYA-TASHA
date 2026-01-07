from js import document

def calculate_gwa(event=None):
    fname = document.getElementById("firstname").value
    lname = document.getElementById("lastname").value

    # Name Checker
    if fname == "" or lname == "":
        document.getElementById("res").innerText = "Please enter your full name."
        return

    try:
        science = float(document.getElementById("science").value)
        math = float(document.getElementById("math").value)
        english = float(document.getElementById("english").value)
        ss = float(document.getElementById("ss").value)
        ict = float(document.getElementById("ict").value)
        pe = float(document.getElementById("pe").value)
    except:
        document.getElementById("res").innerText = "Please fill in all grade boxes."
        return

    
    grades = [science, math, english, ss, ict, pe]

    # Grade Approval
    for g in grades:
        if g < 0 or g > 100:
            document.getElementById("res").innerText = "Grades must be between 0 and 100."
            return

    gwa = sum(grades) / 6

    # Pass or Fail?
    if gwa >= 75:
        status = "PASSED"
    else:
        status = "FAILED"

    # Honor Message :D
    if gwa >= 90:
        honor = " With Honors!"
    else:
        honor = ""

    # Result:
    document.getElementById("res").innerText = (
        f"Hello {fname} {lname}!\n"
        f"Your GWA is {gwa:.2f}\n"
        f"Status: {status}{honor}"
    )

