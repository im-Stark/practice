function findDoublers(word) {
  let arr = [];
  for (let i = 0; i < word.length; i++) {
    arr.push(word[i]);
    arr.sort();
    for (let n = 0; n < arr.length; n++) {
      if (arr[n] === arr[n + 1]) {
        console.log("same");
      }
    }
  }
}
let result = findDoublers("helolo");
console.log(result);
/*
TASK E: 

Shunday function tuzing, u bitta string argumentni qabul qilib osha stringni teskari qilib return qilsin.
MASALAN: getReverse("hello") return qilsin "olleh"

*/

// function getReverse(a) {
//   let b = "";
//   b = a.split("").reverse().join("");
//   return b;
// }

// const result = getReverse("apple");
// console.log(result);
