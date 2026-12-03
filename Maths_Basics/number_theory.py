# -*- coding: utf-8 -*-

KEY = "number_theory"
TITLE = "Number theory basics"
BRAND = "Maths basics · Number theory"
SUBTITLE = "Divisors, primes, gcd and lcm, remainders and bases · maths only, no code · for Part III"

LEAD = ("Number theory is the maths of whole numbers: how they split into smaller ones, what two "
        "numbers have in common, and what is left over after dividing. You need only a pencil and "
        "paper. Every section ends with questions: type your answer and press **Check** (or Enter). "
        "Stuck? Open the hint first, and the solution only after a real try.")

CODE_LESSONS = [
    ("20_Number_Theory_I", "divisors, primes, gcd and lcm, breaking into primes and other bases "
                           "(sections 1, 3, 4, 5 and 7)"),
    ("21_Sieve", "the sieve of Eratosthenes from section 3, for every number up to a million"),
    ("22_Number_Theory_II", "remainders and repeating last digits (section 6)"),
]

SECTIONS = [

("div", "1. Divisors and multiples", [
 ("p", "`3` **divides** `12`, because `12 = 3 × 4` with nothing left over. We say that 3 is a "
       "**divisor** of 12, and that 12 is a **multiple** of 3."),
 ("p", "The multiples of 3 are 3, 6, 9, 12, 15, … and they go on for ever. The divisors of 12 are "
       "only 1, 2, 3, 4, 6 and 12: a short list that ends at 12 itself."),
 ("p", "Divisors come in **pairs**. Each time `a × b = 12`, both `a` and `b` are divisors: "
       "`1 × 12`, `2 × 6`, `3 × 4`. Think of 12 squares laid out as a rectangle: 1 row of 12, "
       "2 rows of 6 or 3 rows of 4. Each rectangle is one pair."),
 ("p", "So you only have to find the smaller number of each pair. When do you stop? For 36: "
       "`1 × 36`, `2 × 18`, `3 × 12`, `4 × 9`, `6 × 6`. The next pair would be `9 × 4`, which you "
       "already have. Stop as soon as the small number times itself is bigger than the number."),
 ("widget", "rect", "Change the number and watch its rectangles. Each rectangle is a pair of divisors.",
  {"n": 36}),
 ("note", "A **perfect square** such as `36 = 6 × 6` has one pair made of the same number twice, so "
          "it has an **odd** number of divisors. Every other number has an even number of them."),
 ("q", "List all the divisors of 36. Separate them with commas.",
  [1, 2, 3, 4, 6, 9, 12, 18, 36],
  "Write the pairs: `1 × 36`, `2 × 18`, … and stop at `6 × 6`.",
  "`1 × 36`, `2 × 18`, `3 × 12`, `4 × 9`, `6 × 6` give 1, 2, 3, 4, 6, 9, 12, 18 and 36."),
 ("q", "How many divisors does 100 have?",
  9,
  "Find the pairs `a × b = 100` with `a` up to 10.",
  "`1 × 100`, `2 × 50`, `4 × 25`, `5 × 20`, `10 × 10`. That is 4 pairs of two and one single 10: "
  "**9** divisors."),
 ("q", "How many multiples of 7 are there from 1 to 100?",
  14,
  "How many times does 7 fit into 100? Drop the remainder.",
  "`100 ÷ 7 = 14` with remainder 2. The multiples are `7 × 1`, `7 × 2`, …, `7 × 14 = 98`: **14** of them."),
 ("mc", "Which of these numbers has an odd number of divisors?",
  ["24", "49", "50", "99"], 1,
  "49 is a perfect square, `7 × 7`. Its divisors are 1, 7 and 49: three of them."),
]),

("rules", "2. Divisibility rules", [
 ("p", "Often you can tell whether a number divides another without dividing at all, just by "
       "looking at its digits."),
 ("table", ["Divides by", "Check", "Example"], [
   ["2", "the last digit is even: 0, 2, 4, 6 or 8", "3 578"],
   ["5", "the last digit is 0 or 5", "1 235"],
   ["10", "the last digit is 0", "4 560"],
   ["4", "the last two digits make a multiple of 4", "7 316, because `16 = 4 × 4`"],
   ["3", "the sum of the digits divides by 3", "471, because `4 + 7 + 1 = 12`"],
   ["9", "the sum of the digits divides by 9", "7 236, because `7 + 2 + 3 + 6 = 18`"],
   ["6", "it divides by 2 **and** by 3", "714: even, and `7 + 1 + 4 = 12`"],
 ]),
 ("p", "**Why the last digit for 2, 5 and 10?** Because 10 divides by 2, by 5 and by 10, every full "
       "ten does too. Only the last digit is left to check. For 4, look at the last two digits, "
       "because `100 = 4 × 25` and so every full hundred divides by 4."),
 ("p", "**Why the digit sum for 3 and 9?** Because `10 = 9 + 1`, `100 = 99 + 1`, `1000 = 999 + 1`. "
       "So `471 = 4 × 99 + 7 × 9 + (4 + 7 + 1)`. The parts `4 × 99` and `7 × 9` always divide by 9 "
       "(and so by 3), which leaves only the digit sum to decide."),
 ("note", "Careful with 6: it needs **both** tests. 15 has digit sum 6, but it is odd, so 6 does not "
          "divide it."),
 ("q", "Which of 2, 3, 4, 5, 6, 9 and 10 divide 1 470? Type all of them, separated by commas.",
  [2, 3, 5, 6, 10],
  "Last digit 0. Digit sum `1 + 4 + 7 + 0 = 12`. Last two digits 70.",
  "It ends in 0, so 2, 5 and 10 divide it. The digit sum is 12, so 3 divides it but 9 does not. "
  "It divides by 2 and by 3, so by 6 too. 70 is not a multiple of 4. Answer: 2, 3, 5, 6, 10."),
 ("q", "The four-digit number `37?4` divides by 9. Which digit is hidden by the question mark?",
  4,
  "The digits you can see add up to `3 + 7 + 4 = 14`. Which multiple of 9 comes next?",
  "`14 + ?` must be a multiple of 9, and the hidden digit is 0–9, so `14 + ? = 18`: the digit is "
  "**4**. Check: `3744 = 9 × 416`."),
 ("q", "What is the smallest digit you can write in place of `?` so that `52?` divides by 6?",
  2,
  "It must be even, and its digit sum must divide by 3.",
  "The digit sum `5 + 2 + ?` must be 9, 12 or 15, so `?` is 2, 5 or 8. It must also be even: 2 or 8. "
  "The smallest is **2**: `522 = 6 × 87`."),
 ("mc", "Does 9 divide 123 456 789?",
  ["Yes", "No"], 0,
  "`1 + 2 + 3 + … + 9 = 45`, and 45 divides by 9, so yes."),
]),

("prime", "3. Prime numbers", [
 ("p", "A **prime** number has exactly two divisors: 1 and itself. 2, 3, 5, 7, 11 and 13 are primes. "
       "A number with more than two divisors is **composite**, like `12 = 3 × 4`."),
 ("p", "**1 is not prime**: it has only one divisor. **2 is the only even prime**: every other even "
       "number divides by 2 as well."),
 ("p", "To test a number, try dividing it by 2, 3, 5, 7 and so on. Thanks to the pairs from section 1 you can "
       "stop early. If 97 had a pair of divisors, the smaller one would be at most 9, because "
       "`10 × 10 = 100` is already more than 97. So trying 2, 3, 5 and 7 is enough. None of them "
       "divides 97, so **97 is prime**."),
 ("p", "You only need to try primes: if 9 divided the number, 3 would divide it too, and you have "
       "already tried 3."),
 ("h3", "The sieve of Eratosthenes"),
 ("p", "To find **all** the primes up to 100 at once, write the numbers out. Circle 2 and cross out "
       "every other multiple of 2. The smallest number left, 3, is prime: circle it and cross out its "
       "multiples. Then 5, then 7. Every number still standing is prime."),
 ("widget", "sieve", "Sieve the numbers up to 100. Click the smallest number that is not crossed out."),
 ("note", "Why can you stop after 7? The next prime is 11, and a number whose smallest prime divisor "
          "is 11 is at least `11 × 11 = 121`, which is more than 100."),
 ("mc", "Is 91 prime?",
  ["Yes", "No"], 1,
  "No: `91 = 7 × 13`. It looks prime, which is why it is a favourite trick question."),
 ("q", "How many primes are there below 30?",
  10,
  "List them: 2, 3, 5, 7, 11, … and do not forget 2.",
  "2, 3, 5, 7, 11, 13, 17, 19, 23 and 29: **10** primes."),
 ("q", "To test whether 143 is prime, what is the largest prime you might have to try?",
  11,
  "Which is the largest number whose square is not bigger than 143?",
  "`11 × 11 = 121` is not more than 143, but `12 × 12 = 144` is. So the smaller number of any pair is "
  "at most 11, and the largest prime to try is **11**. In fact `143 = 11 × 13`, so 143 is not prime."),
 ("q", "There is exactly one prime between 110 and 120. Which is it?",
  113,
  "Skip the even numbers. Test the rest with 3 (digit sum), 5 (last digit) and 7.",
  "111 (digit sum 3) and 117 (digit sum 9) divide by 3, 115 divides by 5, and `119 = 7 × 17`. "
  "Only **113** is left, and none of 2, 3, 5 and 7 divides it."),
]),

("factor", "4. Breaking a number into primes", [
 ("p", "Every whole number bigger than 1 can be written as a product of primes, and in **only one "
       "way** (apart from the order): `60 = 2 × 2 × 3 × 5`. Primes are the building blocks, and "
       "every other number is built from them."),
 ("p", "To find the primes, divide by the smallest prime that fits, write the result underneath, "
       "and repeat until you reach 1. The primes on the right, multiplied together, give back the "
       "number."),
 ("p", "Repeated primes are written as **powers**: `360 = 2 × 2 × 2 × 3 × 3 × 5 = 2^3 × 3^2 × 5`. "
       "The small 3 in `2^3` means three twos multiplied together."),
 ("widget", "factor", "Type any number up to 99 999 and see its ladder.", {"n": 360}),
 ("h3", "Counting divisors"),
 ("p", "Every divisor of 360 is built from the same primes, using each one at most as many times. "
       "The 2 can be used 0, 1, 2 or 3 times (4 choices), the 3 can be used 0, 1 or 2 times "
       "(3 choices), and the 5 can be used 0 or 1 times (2 choices). So 360 has `4 × 3 × 2 = 24` "
       "divisors. **Add one to each power and multiply.**"),
 ("factor", "Break 84 into primes. Type it like 2 * 2 * 3, or with a power, 2^2 * 3 "
            "(the * means ×).",
  84,
  "84 is even. Divide by 2 as long as you can, then try 3.",
  "84 → 42 → 21 (two 2s), 21 → 7 (a 3), and 7 is prime: `84 = 2^2 × 3 × 7`."),
 ("factor", "Break 1 000 into primes.",
  1000,
  "`1000 = 10 × 10 × 10`, and `10 = 2 × 5`.",
  "`1000 = (2 × 5) × (2 × 5) × (2 × 5) = 2^3 × 5^3`."),
 ("q", "How many divisors does 72 have?",
  12,
  "First break 72 into primes, then add one to each power and multiply.",
  "`72 = 2^3 × 3^2`, so it has `(3 + 1) × (2 + 1) = 12` divisors: "
  "1, 2, 3, 4, 6, 8, 9, 12, 18, 24, 36, 72."),
 ("q", "What is the smallest number with exactly 6 divisors?",
  12,
  "Adding one to each power and multiplying must give 6. So it is one prime to the power 5 (`p^5`), "
  "or two primes with powers 2 and 1 (`p^2 × q`). Use the smallest primes.",
  "`2^5 = 32` has 6 divisors, but `2^2 × 3 = 12` is smaller: 1, 2, 3, 4, 6, 12. "
  "No number below 12 has more than 4 divisors, so the answer is **12**."),
]),

("gcd", "5. Greatest common divisor and least common multiple", [
 ("p", "The **greatest common divisor** of two numbers, written `gcd`, is the largest number that "
       "divides both. Divisors of 12: 1, 2, 3, 4, 6, 12. Divisors of 18: 1, 2, 3, 6, 9, 18. "
       "In both lists: 1, 2, 3, 6. So `gcd(12, 18) = 6`."),
 ("p", "The **least common multiple**, written `lcm`, is the smallest number that both divide. "
       "Multiples of 4: 4, 8, 12, 16, … Multiples of 6: 6, 12, 18, … The first one in both lists is "
       "12, so `lcm(4, 6) = 12`."),
 ("h3", "Euclid's shortcut"),
 ("p", "Listing divisors gets slow for big numbers. More than 2 000 years ago Euclid noticed that "
       "any common divisor of 48 and 36 also divides their difference, `48 − 36 = 12`. So the gcd "
       "does not change if you replace the larger number by the remainder after dividing:"),
 ("list", ["`48 = 1 × 36 + 12`, so now find `gcd(36, 12)`;",
           "`36 = 3 × 12 + 0`. The remainder is 0, so the answer is the last divisor: "
           "`gcd(48, 36) = 12`."]),
 ("widget", "euclid", "Pick two numbers and step through Euclid's method.", {"a": 48, "b": 36}),
 ("h3", "Using the primes"),
 ("p", "If you know the primes: `360 = 2^3 × 3^2 × 5` and `84 = 2^2 × 3 × 7`. The gcd takes each "
       "prime that is in **both**, with the **smaller** power: `2^2 × 3 = 12`. The lcm takes **every** "
       "prime, with the **larger** power: `2^3 × 3^2 × 5 × 7 = 2520`."),
 ("p", "A handy fact: `gcd × lcm` is always the two numbers multiplied. For 12 and 18: "
       "`6 × 36 = 216 = 12 × 18`. So `lcm(a, b) = a × b ÷ gcd(a, b)`."),
 ("note", "Which one does a word problem want? Cutting into the **largest equal pieces** needs the "
          "**gcd**. Things that **meet again** need the **lcm**."),
 ("q", "What is `gcd(48, 180)`?",
  12,
  "Euclid: `180 = 3 × 48 + 36`. Continue with 48 and 36.",
  "`180 = 3 × 48 + 36`, `48 = 1 × 36 + 12`, `36 = 3 × 12 + 0`. So the gcd is **12**."),
 ("q", "What is `lcm(8, 12)`?",
  24,
  "List the multiples of 12 and find the first one that 8 divides.",
  "12 and 8 do not match, 24 does: `24 = 3 × 8`. So `lcm(8, 12) = 24`. "
  "Or: `8 × 12 ÷ gcd(8, 12) = 96 ÷ 4 = 24`."),
 ("q", "Two buses leave the station together at 8:00. One comes back every 12 minutes, the other "
       "every 18 minutes. At what time are they next at the station together? Type it like 9:15.",
  "8:36|08:36|8.36|08.36",
  "They meet again after a number of minutes that both 12 and 18 divide.",
  "`lcm(12, 18) = 36`, so they meet again 36 minutes later, at **8:36**."),
 ("q", "Two ribbons, 84 cm and 126 cm long, are cut into pieces that are all the same length, as long "
       "as possible, with nothing left over. How long is each piece, in cm?",
  42,
  "The length must divide both 84 and 126, and be as large as possible.",
  "`gcd(84, 126)`: `126 = 1 × 84 + 42`, `84 = 2 × 42 + 0`. Each piece is **42 cm**, "
  "and there are `2 + 3 = 5` pieces."),
 ("q", "The gcd of two numbers is 6 and their lcm is 72. One of the numbers is 18. What is the other?",
  24,
  "Use `gcd × lcm = a × b`.",
  "`6 × 72 = 432 = 18 × ?`, so the other number is `432 ÷ 18 = 24`. "
  "Check: `gcd(18, 24) = 6` and `lcm(18, 24) = 72`."),
]),

("rem", "6. Remainders", [
 ("p", "`17 ÷ 5 = 3` with **remainder** 2, because `17 = 5 × 3 + 2`. The remainder is always smaller "
       "than the number you divide by: dividing by 5 leaves 0, 1, 2, 3 or 4."),
 ("p", "Remainders go round in a circle, like a clock. On a 12-hour clock, 15 hours after "
       "12 o'clock the hand points at 3, because `15 = 12 × 1 + 3`. The days of the week are a clock "
       "with 7 positions."),
 ("widget", "clock", "Change the number and watch where it lands. Set “Divide by” to 7 for the days of the week.",
  {"m": 12, "n": 15}),
 ("h3", "Adding and multiplying remainders"),
 ("p", "To find the remainder of a sum, add the remainders instead, and take the remainder again if "
       "it got too big. `23 + 19` divided by 5: 23 leaves 3, 19 leaves 4, and `3 + 4 = 7` leaves "
       "**2**. Check: `42 = 5 × 8 + 2`."),
 ("p", "The same works for products: `23 × 19` divided by 5 leaves the same as `3 × 4 = 12`, "
       "which is **2**. Check: `437 = 5 × 87 + 2`."),
 ("h3", "Last digits repeat"),
 ("p", "The last digit of a number is its remainder when divided by 10. Look at the powers of 2: "
       "2, 4, 8, 16, 32, 64, 128, 256, … The last digits go 2, 4, 8, 6, 2, 4, 8, 6, … round and "
       "round, every 4 steps."),
 ("p", "So to find the last digit of `2^50`, divide 50 by 4: `50 = 4 × 12 + 2`. After 12 full rounds "
       "you are at step 2 of the cycle, and the last digit is **4**."),
 ("q", "What is the remainder when 100 is divided by 7?",
  2,
  "Find the largest multiple of 7 that is not bigger than 100.",
  "`100 = 7 × 14 + 2`, so the remainder is **2**."),
 ("q", "Today is Monday. What day of the week will it be in 100 days?",
  "wednesday|wed",
  "Every 7 days it is Monday again. What is left after the full weeks?",
  "`100 = 7 × 14 + 2`. After 14 full weeks it is Monday again, then 2 more days: **Wednesday**."),
 ("q", "What is the last digit of `3^2026`?",
  9,
  "The last digits of 3, 9, 27, 81, 243, … repeat. How long is the cycle?",
  "The last digits go 3, 9, 7, 1 and repeat every 4 steps. `2026 = 4 × 506 + 2`, so it is the "
  "2nd in the cycle: **9**."),
 ("q", "What is the remainder when `1234 × 5678` is divided by 5?",
  2,
  "Do not multiply! Find the remainder of each number first.",
  "1234 leaves 4 and 5678 leaves 3 (look at the last digits). `4 × 3 = 12` leaves **2**."),
 ("q", "A number leaves remainder 4 when divided by 9. What remainder does 5 times that number leave?",
  2,
  "Multiply the remainder by 5, then take the remainder again.",
  "`4 × 5 = 20 = 9 × 2 + 2`, so the remainder is **2**. Try it with 13: `5 × 13 = 65 = 9 × 7 + 2`."),
]),

("base", "7. Numbers in other bases", [
 ("p", "We write numbers in **base 10**: 3 507 means 3 thousands, 5 hundreds, 0 tens and 7 ones. "
       "Each place is worth 10 times the place to its right."),
 ("p", "Computers use **base 2**, called **binary**. Its places are worth 1, 2, 4, 8, 16, … and each "
       "digit is 0 or 1. So `1101` in binary is `8 + 4 + 0 + 1 = 13`."),
 ("p", "To go from base 10 to base 2, divide by 2 again and again and write down the remainders. "
       "Then read them from the bottom up:"),
 ("table", ["Number", "÷ 2", "Remainder"], [
   ["13", "6", "1"], ["6", "3", "0"], ["3", "1", "1"], ["1", "0", "1"]]),
 ("p", "Read upwards: 1, 1, 0, 1. So 13 is `1101` in binary."),
 ("widget", "base", "Click the lamps to switch places on and off, or type a number.", {"n": 13}),
 ("p", "The same works for any base. In base 5 the places are worth 1, 5, 25, 125, … and the "
       "digits are 0–4."),
 ("q", "The binary number `10110` is which number in base 10?",
  22,
  "From the right, the places are worth 1, 2, 4, 8, 16.",
  "`16 + 0 + 4 + 2 + 0 = 22`."),
 ("q", "Write 25 in binary.",
  11001,
  "Divide by 2 and collect the remainders, or find which of 16, 8, 4, 2, 1 add up to 25.",
  "`25 = 16 + 8 + 1`, so in binary it is **11001**."),
 ("q", "What is the largest number you can write with 5 binary digits? Give it in base 10.",
  31,
  "Make every digit 1.",
  "`11111 = 16 + 8 + 4 + 2 + 1 = 31`. That is one less than the next place, 32."),
 ("q", "The number `234` in base 5 is which number in base 10?",
  69,
  "In base 5 the places are worth 25, 5 and 1.",
  "`2 × 25 + 3 × 5 + 4 × 1 = 50 + 15 + 4 = 69`."),
]),

("mix", "8. Mixed problems", [
 ("p", "These problems mix the ideas above, the way a competition does. Take your time: write things "
       "down, list small cases and look for a pattern."),
 ("q", "What is the smallest number that every number from 1 to 10 divides?",
  2520,
  "You need the lcm of 1, 2, …, 10. Which primes, and which powers of them, must it contain?",
  "It needs `2^3` (for 8), `3^2` (for 9), 5 and 7: `8 × 9 × 5 × 7 = 2520`."),
 ("q", "A basket holds fewer than 400 eggs. Counting them in twos, threes, fours, fives or sixes always "
       "leaves 1 egg over, but counting them in sevens leaves none. How many eggs are there?",
  301,
  "One egg fewer would divide by 2, 3, 4, 5 and 6. What is `lcm(2, 3, 4, 5, 6)`?",
  "The number is one more than a multiple of `lcm(2, 3, 4, 5, 6) = 60`: 61, 121, 181, 241, 301, 361. "
  "Only `301 = 7 × 43` divides by 7."),
 ("q", "How many zeros are there at the end of `1 × 2 × 3 × … × 20`?",
  4,
  "Each zero at the end comes from a `10 = 2 × 5`. There are plenty of 2s, so count the 5s.",
  "Only 5, 10, 15 and 20 bring a 5, one each. So there are 4 tens, and **4** zeros."),
 ("q", "I am a two-digit number. 9 divides me, and my tens digit is 3 more than my ones digit. "
       "Who am I?",
  63,
  "My digit sum is 9 or 18.",
  "The digits add up to 9 (18 would need 99, whose digits are equal). Two digits that add to 9 and "
  "differ by 3 are 6 and 3: **63**."),
 ("q", "What is the remainder when `2^100` is divided by 7?",
  2,
  "Find the remainders of 2, 4, 8, 16, 32, … when divided by 7. They repeat.",
  "The remainders go 2, 4, 1, 2, 4, 1, … every 3 steps. `100 = 3 × 33 + 1`, so it is the first in "
  "the cycle: **2**."),
]),

]
