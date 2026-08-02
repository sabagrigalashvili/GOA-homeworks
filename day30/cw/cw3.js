function checkAge(age) {
    if (age >= 0 && age <= 12) {
        return "ბავშვი";
    } else if (age >= 13 && age <= 17) {
        return "მოზარდი";
    } else if (age >= 18 && age <= 64) {
        return "ზრდასრული";
    } else if (age >= 65 && age <= 100) {
        return "მოხუცი";
    }
}

console.log(checkAge(10));
console.log(checkAge(15));
console.log(checkAge(25));
console.log(checkAge(70));