'use strict';

const twoSum = (values, target) => {
  const valuesMap = new Map();

  for (let i = 0; i < values.length; i++) {
    const num = values[i];

    if (!valuesMap.has(num)) {
      valuesMap.set(num, i);
    }

    const valueNeeded = target - num;

    if (valuesMap.has(valueNeeded) && valuesMap.get(valueNeeded) !== i) {
      return [i, valuesMap.get(valueNeeded)];
    }
  }

  return null;
};

console.log(twoSum([4, 13, 6], 10)); // [0, 2] or [2, 0]
console.log(twoSum([5, 5], 10)); // [0, 1] or [1, 0]
console.log(twoSum([0, 8], 8)); // [0, 1] or [1, 0]
console.log(twoSum([-3, 7, 2], 4)); // [0, 1] or [1, 0]
console.log(twoSum([4], 8)); // null
console.log(twoSum([1, 4], 20)); // null
console.log(twoSum([6, 1, 9], 15)); // [0, 2] or [2, 0]
console.log(twoSum([3, 2, 4], 6)); // [1, 2] or [2, 1]
