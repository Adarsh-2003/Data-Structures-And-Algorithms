'use strict';

const twoSum = (values, target) => {
  if (values.length <= 1) return null;

  const valuesMap = new Map();

  for (let i = 0; i < values.length; i++) {
    valuesMap.set(values[i], i);
  }

  for (let j = 0; j < values.length; j++) {
    const valueNeeded = target - values[j];

    if (valuesMap.has(valueNeeded) && valuesMap.get(valueNeeded) !== j) {
      return [j, valuesMap.get(valueNeeded)];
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
