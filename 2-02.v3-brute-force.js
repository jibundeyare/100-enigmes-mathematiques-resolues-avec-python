// 100 énigmes mathématiques résolues avec python
// 2.02

function sumFunction1(list) {
    let my_sum = 0;

    for (let key in list) {
        my_sum += list[key];
    }

    return my_sum;
}

let sumFunction2 = (accumulator, currentValue) => {
    return accumulator + currentValue
};

let my_sum = 0;
let numbers = [];

for (let i = 1; i < 500; i++) {
    numbers.push(i)
    my_sum = sumFunction1(numbers);

    // alternative method to compute the sum of integers in an array
    // my_sum = numbers.reduce(sumFunction2);

    while (my_sum > 1000) {
        numbers.shift();
        my_sum = sumFunction1(numbers);

        // alternative method to compute the sum of integers in an array
        // my_sum = numbers.reduce(sumFunction2);
    }

    if (my_sum == 1000) {
        console.log(numbers);
    }
}

