function checkNumber(num) {
    if (num > 0) {
        return "რიცხვი დადებითია";
    } else {
        return "რიცხვი უარყოფითია";
    }
}

console.log(checkNumber(10));
console.log(checkNumber(-5));