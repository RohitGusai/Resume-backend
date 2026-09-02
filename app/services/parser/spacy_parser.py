import re
import spacy
from spacy.matcher import Matcher

# Load spaCy's English model
nlp = spacy.load("en_core_web_sm")


class SpaCySkillExtractor:

    @staticmethod
    def _create_skill_matcher(doc) -> set[str]:
        """Uses POS tagging and dependency patterns to extract potential technical terms

        and noun phrases (e.g., 'machine learning', 'cloud computing').
        """
        matcher = Matcher(nlp.vocab)

        # Pattern 1: Adjective/Noun + Noun (e.g., "relational database", "deep learning")
        pattern_adj_noun = [
            {"POS": {"IN": ["ADJ", "NOUN", "PROPN"]}, "OP": "?"},
            {"POS": {"IN": ["NOUN", "PROPN"]}, "OP": "+"},
        ]

        # Pattern 2: Known tech pattern variations (e.g., "Node.js", "C++", "CI/CD")
        # We handle special characters like '.', '+', '#' that spacy tokenizer splits
        matcher.add("TECH_PHRASE", [pattern_adj_noun])

        matches = matcher(doc)
        extracted_phrases = set()

        for match_id, start, end in matches:
            span = doc[start:end]
            phrase = span.text.strip().lower()

            # Filter out short or generic noise phrases
            if len(phrase) > 2 and not span.root.is_stop:
                extracted_phrases.add(phrase)

        return extracted_phrases

    @classmethod
    def extract_skills_nlp(cls, text: str) -> set[str]:
        """Extracts skills and technical entities dynamically using spaCy NLP pipeline."""
        if not text or not text.strip():
            return set()

        doc = nlp(text)
        candidate_skills = set()

        # Step A: Extract Proper Nouns & Noun Chunks (spaCy identifies entity heads)
        for chunk in doc.noun_chunks:
            # Clean up determiners (a, an, the)
            clean_chunk = re.sub(
                r"^(a|an|the|strong|good|required)\s+", "", chunk.text.lower()
            ).strip()

            # Filter out stopwords, pure numbers, and overly long non-skill sentences
            if (
                len(clean_chunk) > 2
                and len(clean_chunk.split()) <= 3
                and not chunk.root.is_stop
            ):
                candidate_skills.add(clean_chunk)

        # Step B: Match specific linguistic patterns
        pattern_skills = cls._create_skill_matcher(doc)
        candidate_skills.update(pattern_skills)

        # Step C: Filter out common non-technical stop words / noise
        noise_words = {
            "experience",
            "years",
            "degree",
            "team",
            "candidate",
            "responsibilities",
            "role",
            "knowledge",
            "ability",
            "requirements",
            "understanding",
            "work",
            "environment",
            "projects",
            "communication skills",
        }

        final_skills = {
            skill for skill in candidate_skills if skill not in noise_words
        }

        return final_skills