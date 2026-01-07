from js import document

def show_club(event):
    club = document.getElementById("club").value
    result = document.getElementById("res")

    if club == "":
        result.innerText = "Please select a club."
    else:
        if club == "robotics":
            result.innerText = (
                "Robotics Club\n"
                "Description: Build and program robots for competitions.\n"
                "Meeting Time: Every Tuesday 3:45–5:30 PM\n"
                "Location: Computer Lab\n"
                "Advisor: Ms. Pasco\n"
                "Members: 18\n"
                "Category: Academic"
            )
        else:
            if club == "dance":
                result.innerText = (
                    "Dance Club\n"
                    "Description: Focuses on choreography, performances, and promoting creativity through dance.\n"
                    "Meeting Time: Every Tuesday 4:00–5:30 PM\n"
                    "Location: Auditorium\n"
                    "Advisor: Ms. Pasco\n"
                    "Members: 20\n"
                    "Category: Creative"
                )
            else:
                if club == "sports":
                    result.innerText = (
                        "Sports Club\n"
                        "Description: Improve athletic skills and teamwork.\n"
                        "Meeting Time: Every Friday 4:00–6:00 PM\n"
                        "Location: Gymnasium\n"
                        "Advisor: Coach Santos\n"
                        "Members: 30\n"
                        "Category: Athletic"
                    )