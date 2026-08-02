let num1 = parseInt(prompt("Enter first number"));
let num2 = parseInt(prompt("Enter second number"));

if (num1 > num2) {
    console.log("პირველი რიცხვი მეტია მეორეზე");
}
else if (num2 > num1) {
    console.log("მეორე რიცხვი მეტია პირველზე");
}
else {
    console.log("რიცხვები ტოლია");
}