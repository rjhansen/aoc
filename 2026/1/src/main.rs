//! Implements a solution for the 2026 Advent of Code, Day 1.

// Usage:
//
// aoc-2026-1 < input.txt

// Day one of the Advent of Code asks us to read in a list of numeric
// identifiers, find the three most-used ones, and multiply them
// together. The second part of it requires us to find the three least-
// used ones and multiply them together, too.
//
// A simple command-line app that reads from standard input seems
// appropriate. As an additional challenge I'll add some basic sanity
// checking. Particularly, we should silently skip input lines that
// don't parse as an unsigned 32-bit integer, and if we have more than
// three "top three most used ids" (possible if there are usage ties),
// or fewer than three (possible on very short inputs), we should
// report that.

use std::{
    collections::{HashMap, HashSet},
    io::{self, BufRead},
};

fn main() -> io::Result<()> {
    let mut dict: HashMap<u32, u32> = HashMap::new();

    // This may be a quick one-off, but that's no reason to skip
    // basic input validation. Read standard input in one line at
    // a time, skipping over any line which can't be parsed into
    // an unsigned 32-bit integer.
    for line in io::stdin().lock().lines() {
        match line {
            Ok(foo) => match foo.parse::<u32>() {
                Ok(num) => *dict.
                    entry(num).
                    or_insert(0) += 1,
                Err(_) => {}
            },
            Err(_) => {}
        }
    }

    // Now that we have a dictionary mapping ids to how often
    // they're used, figure out a way to devise the top three
    // most (or least) frequently used ones.
    let sorted_vals: HashSet<u32> = {
        let mut v = dict.values().copied().collect::<Vec<u32>>();
        // This sort_unstable_by will choose the least frequently
        // used ones. To get the most frequently, change the comparison
        // to "y.cmp(x)".
        v.sort_unstable_by(|x, y| x.cmp(y));
        v.truncate(3);
        v.into_iter().collect()
    };

    // acc contains the multiplicative product of our ids;
    // total represents how many we multiplied. If total is not
    // 3, either we were given bogus input or our internal logic
    // is bad.
    let mut acc = 1;
    let mut total = 0;
    for (k, v) in &dict {
        if sorted_vals.contains(v) {
            acc *= k;
            total += 1;
        }
    }

    if 3 == total {
        println!("{}", acc);
    } else {
        println!("Error in either input or internal logic");
    }
    Ok(())
}
