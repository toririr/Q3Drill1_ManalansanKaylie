from js import document

def Operation(event):
    n1 = document.getElementById("num1").value
    n2 = document.getElementById("num2").value
    n3 = document.getElementById("num3").value
    n4 = document.getElementById("num4").value
    n5 = document.getElementById("num5").value

    
    if n1 == "" or n2 == "" or n3 == "" or n4 == "" or n5 == "":
        document.getElementById("result").innerHTML = "Please enter all numbers."

    else:

        if (not n1.isdigit() or not n2.isdigit() or not n3.isdigit()
            or not n4.isdigit() or not n5.isdigit()):
            document.getElementById("result").innerHTML = "Please enter valid numbers!"

        else:
            n1 = float(n1)
            n2 = float(n2)
            n3 = float(n3)
            n4 = float(n4)
            n5 = float(n5)

            avg = (n1 + n2 + n3 + n4 + n5) / 5
            document.getElementById("result").innerHTML = f"Average: {avg}"