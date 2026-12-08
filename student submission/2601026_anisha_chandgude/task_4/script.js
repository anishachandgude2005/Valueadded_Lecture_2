async function add(){
    num1=Number(document.getElementById("num1").value);
    num2=Number(document.getElementById("num2").value);
    const response= await fetch("http://127.0.0.1:8000/addition",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body: JSON.stringify({
            num1:num1,
            num2:num2
        })
    });

    const data=await response.json();
    //console.log(data.addition);
    document.getElementById("result").innerHTML =
    "Result: " + data.result;
    
}

async function sub(){
    num1=Number(document.getElementById("num1").value);
    num2=Number(document.getElementById("num2").value);
    const response= await fetch("http://127.0.0.1:8000/subtraction",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body: JSON.stringify({
            num1:num1,
            num2:num2
        })
    });

    const data=await response.json();
    //console.log(data.addition);
    document.getElementById("result").innerHTML =
    "Result: " + data.result;
    
}

async function mul(){
    num1=Number(document.getElementById("num1").value);
    num2=Number(document.getElementById("num2").value);
    const response= await fetch("http://127.0.0.1:8000/multiplication",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body: JSON.stringify({
            num1:num1,
            num2:num2
        })
    });

    const data=await response.json();
    //console.log(data.addition);
    document.getElementById("result").innerHTML =
    "Result: " + data.result;
    
}

async function div(){
    num1=Number(document.getElementById("num1").value);
    num2=Number(document.getElementById("num2").value);
    const response= await fetch("http://127.0.0.1:8000/division",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body: JSON.stringify({
            num1:num1,
            num2:num2
        })
    });

    const data=await response.json();
    if (data.result ==="Division by zero error"){
        document.getElementById("result").innerHTML =
        "Result: " + data.result;
    }
    else{
        document.getElementById("result").innerHTML =
        "Result: " + data.result;
    }
}