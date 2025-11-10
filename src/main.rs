mod valid_wordles;
mod word_list;
mod wordle;

use std::io::{self, Read};
use wordle::{Pattern, prioritize_candidates, test_candidate_words};

fn main() {
    let mut input = String::new();
    io::stdin()
        .read_to_string(&mut input)
        .expect("Could read from stdin");

    if input.is_empty() {
        eprintln!("No input provided");
        return;
    }

    let patterns: Vec<&str> = input.split_whitespace().collect();

    let mut guesses = Vec::new();
    for pattern_str in patterns {
        match Pattern::from_str(pattern_str) {
            Some(pattern) => guesses.push(pattern),
            None => {
                eprintln!(
                    "Invalid pattern: {}. Expected 5 characters (G, Y, or _).",
                    pattern_str
                );
                return;
            }
        }
    }

    let current_candidates = test_candidate_words(&guesses);
    let prioritized = prioritize_candidates(&current_candidates, &guesses);

    if prioritized.is_empty() {
        println!("No wordle candidates found. Hints were too specific.");
        return;
    }

    println!("Most likely wordles:");
    for (word, hints_matched, total_matches) in prioritized.iter().take(10) {
        println!(
            "{} (hints: {}%, wordles: {})",
            word,
            hints_matched * 100 / guesses.len(),
            total_matches
        );
    }

    if let Some((word, _, _)) = prioritized.last() {
        println!("Least likely wordle: {}", word);
    }
}
