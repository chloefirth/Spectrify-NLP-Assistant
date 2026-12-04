import re
import math
from collections import Counter

STOP_WORDS = {
    "a", "about", "above", "after", "again", "against", "all", "am", "an", "and",
    "any", "are", "arent", "as", "at", "be", "because", "been", "before", "being",
    "below", "between", "both", "but", "by", "can", "cant", "cannot", "could",
    "did", "do", "does", "doing", "dont", "down", "during", "each", "few", "for",
    "from", "further", "had", "has", "have", "having", "he", "her", "here", "hers",
    "him", "himself", "his", "how", "i", "if", "in", "into", "is", "it", "its",
    "itself", "more", "most", "my", "myself", "no", "nor", "not", "of", "off",
    "on", "once", "only", "or", "other", "our", "ours", "ourselves", "out", "over",
    "own", "same", "so", "some", "such", "than", "that", "the", "their", "theirs",
    "them", "themselves", "then", "there", "these", "they", "this", "those",
    "through", "to", "too", "under", "until", "up", "very", "was", "we", "were",
    "what", "when", "where", "which", "while", "who", "whom", "why", "with", "you",
    "your", "yours", "yourself", "yourselves"
}

# Stage 3/4: Semantic Archetype Corpus + Brand Strategy Matrix
SEMANTIC_MATRIX = {
    "innovative": {
        "corpus": "innovative futuristic modern cutting-edge disruptive tech smart advanced next-gen pioneering breakthrough",
        "synonyms": ["forward-thinking", "cutting-edge", "disruptive"],
        "emotion": "excitement and curiosity",
        "tone": "Bold, visionary, and pioneering",
        "avoid": "traditional, slow, or status-quo phrasing"
    },
    "sustainable": {
        "corpus": "sustainable eco-friendly green organic ethical planet clean renewable nature responsible conscious",
        "synonyms": ["environmentally responsible", "eco-conscious", "green"],
        "emotion": "trust, care, and well - being",
        "tone": "Conscientious, transparent, and grounded",
        "avoid": "wasteful, purely profit-driven, or superficial language"
    },
    "trustworthy": {
        "corpus": "trustworthy reliable safe secure honest transparent credible dependable proven authentic",
        "synonyms": ["reliable", "transparent", "credible"],
        "emotion": "confidence and peace of mind",
        "tone": "Authoritative, clear, and reassuring",
        "avoid": "hype-heavy, exaggerated, or vague promises"
    },
    "premium": {
        "corpus": "premium luxury luxurious high-end exclusive elite upscale prestige refined bespoke",
        "synonyms": ["high-end", "exclusive", "luxurious"],
        "emotion": "prestige and aspiration",
        "tone": "Sophisticated, polished, and refined",
        "avoid": "cheap, discount-focused, or generic messaging"
    },
    "bold": {
        "corpus": "bold daring fearless courageous powerful energetic loud rebel dynamic impactful",
        "synonyms": ["courageous", "daring", "impactful"],
        "emotion": "empowerment and energy",
        "tone": "Direct, strong, and highly energetic",
        "avoid": "passive, timid, or overly cautious framing"
    },
    "friendly": {
        "corpus": "friendly warm approachable welcoming casual community helpful kind empathetic human",
        "synonyms": ["approachable", "warm", "community-focused"],
        "emotion": "belonging and comfort",
        "tone": "Conversational, open, and empathetic",
        "avoid": "cold, highly formal, or corporate jargon"
    }
}

def tokenize_and_stem(text):
    """Regex tokenization + lightweight suffix stemming (e.g., 'innovating' -> 'innovat')."""
    tokens = re.findall(r'\b\w+\b', text.lower())
    cleaned = []
    for t in tokens:
        if t not in STOP_WORDS and len(t) > 2:
            # Lightweight Porter-style suffix stripping
            stem = re.sub(r'(ing|ed|ly|ies|s)$', '', t)
            cleaned.append(stem if len(stem) >= 3 else t)
    return cleaned

def compute_tfidf_cosine_similarity(query_tokens, corpus_docs):
    """Calculates TF-IDF vectors and Cosine Similarity across brand archetypes."""
    all_docs = list(corpus_docs.values()) + [query_tokens]
    num_docs = len(all_docs)

    # Document Frequency (DF)
    df = Counter()
    for doc in all_docs:
        for term in set(doc):
            df[term] += 1

    # Inverse Document Frequency (IDF)
    idf = {term: math.log((num_docs + 1) / (freq + 1)) + 1 for term, freq in df.items()}

    def to_tfidf_vector(tokens):
        tf = Counter(tokens)
        return {term: (count / len(tokens)) * idf[term] for term, count in tf.items()} if tokens else {}

    query_vec = to_tfidf_vector(query_tokens)
    scores = {}

    for archetype, doc_tokens in corpus_docs.items():
        doc_vec = to_tfidf_vector(doc_tokens)
        dot_product = sum(query_vec.get(t, 0) * doc_vec.get(t, 0) for t in query_vec)
        norm_q = math.sqrt(sum(v ** 2 for v in query_vec.values()))
        norm_d = math.sqrt(sum(v ** 2 for v in doc_vec.values()))
        similarity = (dot_product / (norm_q * norm_d)) if (norm_q and norm_d) else 0.0
        scores[archetype] = round(similarity, 3)

    return scores

# Precompute tokenized archetype corpora
archetype_corpora = {
    key: tokenize_and_stem(data["corpus"]) for key, data in SEMANTIC_MATRIX.items()
}

print("=" * 52)
print("Welcome to Spectrify v4.0 (Zero-Install TF-IDF Engine)")
print("Statistical NLP Vector Space Model: ACTIVE")
print("=" * 52)

# STAGE 1: Collect User Input
brand_name = input("\nWhat is your brand name? ").strip()
industry = input("What industry is your brand in? ").strip()
target_audience = input("Who is your target audience? ").strip()
raw_values = input("Enter core traits/values (e.g., futuristic, eco-friendly, luxury): ")

# STAGE 2: Tokenization & Lightweight Stemming
print("\n[NLP Engine] Tokenizing, stemming, and computing TF-IDF vectors...")
user_tokens = tokenize_and_stem(raw_values)

# STAGE 3 & 4: Cosine Similarity Scoring against Archetype Vector Space
similarity_scores = compute_tfidf_cosine_similarity(user_tokens, archetype_corpora)
matched_archetypes = [
    (arch, score) for arch, score in sorted(similarity_scores.items(), key=lambda x: x[1], reverse=True)
    if score > 0.05
]

synonyms_list, emotions_list, tone_pillars, avoid_guidelines = [], [], [], []
for arch, _ in matched_archetypes:
    data = SEMANTIC_MATRIX[arch]
    synonyms_list.extend(data["synonyms"])
    emotions_list.append(data["emotion"])
    tone_pillars.append(data["tone"])
    avoid_guidelines.append(data["avoid"])

# Fallback defaults if similarity is 0 across all archetypes
if not synonyms_list:
    synonyms_list = ["unique", "dedicated", "specialized"]
if not emotions_list:
    emotions_list = ["positive engagement"]
if not tone_pillars:
    tone_pillars = ["Professional, clear, and authentic"]
if not avoid_guidelines:
    avoid_guidelines = ["generic or inconsistent messaging"]

# STAGE 5: Dynamic Brand Identity Generation
tagline_bold = f"The future of {industry} belongs to the {synonyms_list[0]}."
tagline_emotional = f"Built on {', '.join(user_tokens[:2])}—designed for {target_audience}."
tagline_functional = f"{brand_name}: Elevating the {industry} experience."

print("\n" + "=" * 52)
print("NLP TF-IDF COSINE SIMILARITY DIAGNOSTICS")
print("=" * 52)
print(f"Stemmed User Tokens: {user_tokens}")
for arch, score in sorted(similarity_scores.items(), key=lambda x: x[1], reverse=True):
    status = "MATCHED" if score > 0.05 else "below threshold"
    print(f"• Archetype '{arch:<12}' | Cosine Similarity: {score:.3f} [{status}]")

print("\n" + "=" * 52)
print("GENERATED BRAND IDENTITY SUITE")
print("=" * 52)
print(f"### 1. BRAND DESCRIPTION\n{brand_name} is a powerful force operating within the {industry} sector. By anchoring its operations in a {synonyms_list[0]} philosophy, the brand evokes {', and '.join(set(emotions_list[:2]))} for {target_audience}.\n")


print("### 2. TONE OF VOICE PILLARS")
for pillar in set(tone_pillars):
    print(f"- {pillar}")

print("\n### 3. BRAND LIABILITIES (What to avoid)")
for avoid in set(avoid_guidelines):
    print(f"- Avoid using {avoid}")

print("\n### 4. CONCEPT TAGLINES")
print(f"- [Visionary]:  {tagline_bold}")
print(f"- [Humanized]:  {tagline_emotional}")
print(f"- [Strategic]:  {tagline_functional}")
