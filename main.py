from pyscript import document

def Operation(event):
    # Identity values
    name = document.getElementById("num0").value
    level = document.getElementById("numlevel").value

    try:  # subject values
        English = float(document.getElementById("num1").value)
        Math = float(document.getElementById("num2").value)
        Science = float(document.getElementById("num3").value)
        Filipino = float(document.getElementById("num4").value)
        PE = float(document.getElementById("num5").value)
        ICT = float(document.getElementById("num6").value)
    except Exception:
        document.getElementById("result").innerText = "Please fill in the blanks"
        return


    result = (English + Math + Science + Filipino + PE + ICT) / 6


    output = (
        f"Hello, Good Day! {name}!\n"
        f"Grade Level: {level}\n\n"
        f"Your Grades:\n"
        f"English: {English}\n"
        f"Math: {Math}\n"
        f"Science: {Science}\n"
        f"Filipino: {Filipino}\n"
        f"PE: {PE}\n"
        f"ICT: {ICT}\n\n"
        f"Your Average Grade is: {result:.2f}" 
    )

    document.getElementById("result").innerText = output

