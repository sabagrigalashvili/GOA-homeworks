let number = Number(prompt("Enter a number:"));

if (number > 0 && number % 2 === 0) {
    console.log("თქვენი რიცხვი (" + number + ") არის დადებითი და ლუწი");
}
else if (number > 0 || number % 2 === 0) {
    console.log("თქვენი რიცხვი (" + number + ") არის ან დადებითი ან ლუწი");
}
else {
    console.log("თქვენი რიცხვი არც დადებითი და არც ლუწი");
}