use crate::valid_wordles::VALID_DAILY_WORDS;
use crate::word_list::WORDS;
use rayon::prelude::*;
use std::collections::HashMap;

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Color {
    Green,
    Yellow,
    Gray,
}

impl Color {
    pub fn from_char(ch: char) -> Option<Self> {
        match ch {
            'G' => Some(Color::Green),
            'Y' => Some(Color::Yellow),
            '_' => Some(Color::Gray),
            _ => None,
        }
    }
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Pattern([Color; 5]);

impl Pattern {
    pub fn from_str(s: &str) -> Option<Self> {
        if s.len() != 5 {
            return None;
        }
        
        let colors: Vec<Color> = s.chars().filter_map(Color::from_char).collect();
        if colors.len() != 5 {
            return None;
        }
        
        Some(Pattern([colors[0], colors[1], colors[2], colors[3], colors[4]]))
    }
}

pub fn simulate_guess(candidate: &str, guess: &str) -> Pattern {
    let candidate_chars: Vec<char> = candidate.chars().collect();
    let guess_chars: Vec<char> = guess.chars().collect();
    
    let mut letter_counts: HashMap<char, usize> = HashMap::new();
    for &ch in &candidate_chars {
        *letter_counts.entry(ch).or_default() += 1;
    }
    
    let mut pattern = [Color::Gray; 5];
    for i in 0..5 {
        if guess_chars[i] == candidate_chars[i] {
            pattern[i] = Color::Green;
            *letter_counts.get_mut(&guess_chars[i]).unwrap() -= 1;
        }
    }
    
    for i in 0..5 {
        if pattern[i] == Color::Gray {
            if let Some(count) = letter_counts.get_mut(&guess_chars[i]) {
                if *count > 0 {
                    pattern[i] = Color::Yellow;
                    *count -= 1;
                }
            }
        }
    }
    
    Pattern(pattern)
}

pub fn test_candidate_words(hints: &[Pattern]) -> Vec<&'static str> {
    eprintln!("Cheating with {} other guesses", hints.len());
    
    let results: Vec<&'static str> = VALID_DAILY_WORDS
        .par_iter()
        .filter(|word| is_candidate_word(word, hints))
        .copied()
        .collect();
    
    eprintln!("Found {} potential wordles", results.len());
    results
}

fn is_candidate_word(candidate: &str, hints: &[Pattern]) -> bool {
    hints.into_iter().all(|hint| {
        WORDS
            .into_iter()
            .filter(|&&guess| guess != candidate)
            .any(|&guess| simulate_guess(candidate, guess) == *hint)
    })
}

pub fn prioritize_candidates(
    candidates: &[&'static str],
    hints: &[Pattern],
) -> Vec<(&'static str, usize, usize)> {
    let mut scored: Vec<(&'static str, usize, usize)> = candidates
        .iter()
        .map(|&candidate| {
            let mut hints_matched = 0;
            let mut total_matches = 0;
            
            for hint in hints {
                let matches = VALID_DAILY_WORDS
                    .iter()
                    .filter(|&&guess| guess != candidate && &simulate_guess(candidate, guess) == hint)
                    .count();
                
                if matches > 0 {
                    hints_matched += 1;
                    total_matches += matches;
                }
            }
            
            (candidate, hints_matched, total_matches)
        })
        .collect();

    scored.sort_unstable_by(|a, b| {
        b.1.cmp(&a.1)
            .then_with(|| b.2.cmp(&a.2))
            .then_with(|| a.0.cmp(b.0))
    });

    scored
}
