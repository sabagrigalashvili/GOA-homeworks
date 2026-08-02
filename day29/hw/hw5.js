let num = Number(prompt("Enter a number:"));

let Even = [];
let Odd = [];

if (num % 2 === 0) {
    Even.push(num);
    console.log("Even:", Even);
} else {
    Odd.push(num);
    console.log("Odd:", Odd);
}