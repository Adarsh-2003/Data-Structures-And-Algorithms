'use strict';

const moveZeroes = values => {
  for (let i = 0; i < values.length; i++) {
    if (values[i] !== 0) {
      continue;
    }

    for (let j = i + 1; j < values.length; j++) {
      if (values[j] !== 0) {
        [values[i], values[j]] = [values[j], values[i]];
        break;
      }
    }
  }

  return values;
};

console.log(moveZeroes([0, 4, 0, -2, 7])); // [4, -2, 7, 0, 0]
console.log(moveZeroes([4, 0, 3, 0])); // [4, 3, 0, 0]
console.log(moveZeroes([0, 0])); // [0, 0]
console.log(moveZeroes([2, 3])); // [2, 3]
console.log(moveZeroes([0, 0, 6, 1])); // [6, 1, 0, 0]
console.log(moveZeroes([])); // []
