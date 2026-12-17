// TASK K:

// Shunday function yozing, u string qabul qilsin va string ichidagi unli harflar sonini qaytarsin.
// MASALAN: countVowels("string") return 1;

function countVowels(word) {
  const letters = ["a", "e", "i", "o", "u"];
  let count = 0;
  for (let i = 0; i < letters.length; i++) {
    for (let a = 0; a < word.length; a++) {
      if (letters[i] === word[a]) {
        console.log(word[a]);
        count++;
      }
    }
  }
  return count;
}

const result = countVowels("helelooua");
console.log(result);

// reja deploy qilindi: http://201.18.218.233:3006/

/*
TASK F:

Yagona string argumentga ega findDoublers nomli function tuzing
Agar stringda bittadan ortiq bir xil harflar ishtirok etgan bo'lsa
true yokida false natija qaytarsin.

MASALAN: findDoublers("hello"); natija true qaytadi. Sababi ikki marotaba takrorlangan 'll' harfi mavjud?*/

// function findDoublers(word) {
//   for (let i = 0; i < word.length; i++) {
//     if (word.includes(word[i], i + 1)) {
//       return true;
//     }
//   }
//   return false;
// }

// const result = findDoublers("Helo");
// const result2 = findDoublers("Hello");

// console.log(result);
// console.log(result2);

// function findDoublers(word) {
//   let arr = [];
//   for (let i = 0; i < word.length; i++) {
//     arr.push(word[i]);
//     arr.sort();
//     for (let n = 0; n < arr.length; n++) {
//       if (arr.includes(arr[n], n + 1)) {
//         console.log("same");
//       }
//     }
//   }
// }
// let reslt = findDoublers("helolo");
// console.log(reslt);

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
