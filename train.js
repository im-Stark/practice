/*
TASK E: 

Shunday function tuzing, u bitta string argumentni qabul qilib osha stringni teskari qilib return qilsin.
MASALAN: getReverse("hello") return qilsin "olleh"

*/

function getReverse(a) {
  let b = "";
  b = a.split("").reverse().join("");
  return b;
}

const result = getReverse("apple");
console.log(result);
