let Age = Number(prompt("Enter your age:"));

let AgeList = [];

if (Age >= 18) {
    AgeList.push(true);
} else {
    AgeList.push(false);
}

console.log(AgeList);