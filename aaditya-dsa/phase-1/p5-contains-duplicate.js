'use strict';

const containsDuplicate = values => {
  const obj = {};

  for (const num of values) {
    obj[num] = (obj[num] || 0) + 1;

    if (obj[num] > 1) return true;
  }

  return false;
};

console.log(containsDuplicate([8, 3, 8])); // true
console.log(containsDuplicate([8, 3, 1])); // false
console.log(containsDuplicate([0, 0])); // true
console.log(containsDuplicate([-4, 2, -4])); // true
console.log(containsDuplicate([7])); // false
console.log(containsDuplicate([])); // false
console.log(containsDuplicate([5, 9, 12, 5])); // true
