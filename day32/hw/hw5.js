function checkStatus(Status) {
    if (Status === 1) {
        console.log("-------------------------------");
        console.log("0101011111111101111100000011001");
        console.log("-------------------------------");
        console.log("0101011111111101111100000011001");
    } else {
        console.log("none");
    }
}

let Status = parseInt(prompt("შემოიყვანე Status (1 ან 0):"));

checkStatus(Status);