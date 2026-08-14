function oddNumbers() {
    let numbers = [];
    let i = 1;

    while (i <= 50) {
        if (i % 2 !== 0) {
            numbers.push(i);
        }
        i++;
    }
    console.log(numbers);
}

oddNumbers();