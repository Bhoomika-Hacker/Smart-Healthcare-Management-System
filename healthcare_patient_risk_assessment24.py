# ==========================================================
# Project : Healthcare Patient Risk Assessment System
# Objective : Assess patient's health risk using Python
#             if-elif-else statements.
#
# Problem Statement:
# A hospital wants to automate patient screening by analyzing
# vital signs and previous illness information to classify
# patients into different health risk categories.
# ==========================================================


print("=" * 70)
print("        HEALTHCARE PATIENT RISK ASSESSMENT SYSTEM")
print("=" * 70)


# ==========================================================
# PATIENT DETAILS
# ==========================================================

patient_name = input("Enter Patient Name                     : ")

age = int(input("Enter Patient Age                      : "))

gender = input("Enter Gender                           : ")


# Previous Illness Details

previous_illness = input(
    "Does patient have previous illness? (Yes/No): "
)


if previous_illness.lower() == "yes":

    previous_illness = input(
        "What is your previous illness?           : "
    )

else:

    previous_illness = "None"



attending_doctor = input(
    "Enter Attending Doctor Name              : "
)



# ==========================================================
# VITAL SIGNS
# ==========================================================


temperature = float(
    input("Enter Body Temperature (°C)              : ")
)


heart_rate = int(
    input("Enter Heart Rate (BPM)                   : ")
)


oxygen_level = float(
    input("Enter Oxygen Saturation (SpO2 %)         : ")
)




# ==========================================================
# PATIENT RISK ASSESSMENT
# ==========================================================


print("\n" + "=" * 70)
print("              PATIENT RISK ASSESSMENT")
print("=" * 70)



# Business Rules Implementation


if oxygen_level < 90 or temperature > 40:


    risk_level = "Critical"


    if oxygen_level < 90:

        reason = "Oxygen Saturation is below 90%."


    else:

        reason = "Body Temperature is above 40°C."



    recommendation = [
        "Immediately transfer the patient to ICU.",
        "Monitor oxygen level continuously.",
        "Provide immediate medical attention."
    ]



elif (oxygen_level >= 90 and oxygen_level <= 94) or \
     (temperature >= 38 and temperature <= 40):


    risk_level = "High"


    if oxygen_level >= 90 and oxygen_level <= 94:

        reason = "Oxygen Saturation is between 90% and 94%."


    else:

        reason = "Body Temperature is between 38°C and 40°C."



    recommendation = [
        "Doctor consultation is required.",
        "Patient admission may be required.",
        "Monitor temperature and oxygen level regularly."
    ]



elif heart_rate > 100 or age > 60:


    risk_level = "Medium"


    if heart_rate > 100:

        reason = "Heart Rate is greater than 100 BPM."


    else:

        reason = "Patient age is above 60 years."



    recommendation = [
        "Keep the patient under observation.",
        "Perform regular health monitoring.",
        "Follow doctor's guidance."
    ]



else:


    risk_level = "Low"


    reason = "All health parameters are within normal range."


    recommendation = [
        "Patient is healthy.",
        "Continue regular health checkups.",
        "Patient can go home after consultation."
    ]




# ==========================================================
# DISPLAY PATIENT RESULT
# ==========================================================


print("\nPatient Name       :", patient_name)
print("Age                :", age, "Years")
print("Gender             :", gender)
print("Attending Doctor   :", attending_doctor)
print("Previous Illness   :", previous_illness)


print("\nRisk Level         :", risk_level)
print("Reason             :", reason)


print("Recommendation     :")

for item in recommendation:

    print("-", item)



# ==========================================================
# SENIOR CITIZEN PRIORITY
# ==========================================================


print("\n" + "=" * 70)
print("              SENIOR CITIZEN PRIORITY")
print("=" * 70)



if age >= 75:


    print("Status             : Senior Citizen")
    print("Priority           : Priority Consultation Required")


else:


    print("Status             : Not Applicable")




# ==========================================================
# PATIENT FEEDBACK
# ==========================================================


print("\n" + "=" * 70)
print("              PATIENT FEEDBACK")
print("=" * 70)



feedback = int(
    input("Rate your healthcare experience (1-10): ")
)



if feedback >= 8 and feedback <= 10:


    print("Feedback Rating    : Excellent 💉")
    print("Message            : Thank you for your valuable feedback.")



elif feedback >= 5 and feedback < 8:


    print("Feedback Rating    : Good 🩺")
    print("Message            : Thank you for your feedback. We will continue improving.")



elif feedback >= 1 and feedback < 5:


    print("Feedback Rating    : Needs Improvement 💙")
    print("Message            : We appreciate your feedback and will work on improvements.")



else:


    print("Invalid feedback rating.")
    print("Please enter rating between 1-10.")




# ==========================================================
# END MESSAGE
# ==========================================================


print("\n" + "=" * 70)
print("Thank you for using Healthcare Patient Risk Assessment System")
print("=" * 70)