let num = Number(prompt("Enter a number:"));

let positive = [];
let negative = [];

if (num > 0) {
    positive.push(num);
    console.log("Positive:", positive);
} else {
    negative.push(num);
    console.log("Negative:", negative);
}