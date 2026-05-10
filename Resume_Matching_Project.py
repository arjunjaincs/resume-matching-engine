import math

# ============================================================
# SKILL_ALIASES — exact as provided
# ============================================================
SKILL_ALIASES = {
    "python": "python", "pyhton": "python", "java": "java",
    "javascript": "javascript", "javascrpit": "javascript", "js": "javascript",
    "typescript": "typescript", "typescrpit": "typescript",
    "c++": "cpp", "cpp": "cpp", "r": "r", "kotlin": "kotlin",
    "machinelearning": "machine_learning", "machine learning": "machine_learning",
    "ml": "machine_learning", "sklearn": "machine_learning",
    "deeplearning": "deep_learning", "deep learning": "deep_learning",
    "deep-learning": "deep_learning",
    "tensorflow": "tensorflow", "pytorch": "pytorch", "keras": "keras",
    "nlp": "nlp", "bert": "bert", "xgboost": "xgboost",
    "feature engineering": "feature_engineering",
    "statistics": "statistics", "stats": "statistics",
    "regression": "regression", "clustering": "clustering",
    "data-viz": "data_visualization", "data visualization": "data_visualization",
    "data viz": "data_visualization", "matplotlib": "data_visualization",
    "tableau": "data_visualization", "power-bi": "data_visualization",
    "power bi": "data_visualization", "powerbi": "data_visualization",
    "pandas": "pandas", "numpy": "numpy",
    "react": "react", "reacts": "react", "reactjs": "react",
    "vue": "vue", "vue.js": "vue", "vuejs": "vue",
    "redux": "redux", "tailwind": "tailwind",
    "html/css": "html_css", "html css": "html_css",
    "html": "html_css", "css": "html_css",
    "jest": "jest", "graphql": "graphql",
    "node.js": "nodejs", "nodejs": "nodejs", "node js": "nodejs",
    "flask": "flask",
    "spring boot": "spring_boot", "springboot": "spring_boot",
    "rest api": "rest_api", "rest": "rest_api", "restapi": "rest_api",
    "microservices": "microservices",
    "sql": "sql", "mysql": "mysql", "mysq": "mysql",
    "postgresql": "postgresql", "postgres": "postgresql",
    "mongodb": "mongodb", "redis": "redis",
    "docker": "docker",
    "kubernetes": "kubernetes", "kubernates": "kubernetes", "k8s": "kubernetes",
    "ci/cd": "ci_cd", "cicd": "ci_cd", "ci cd": "ci_cd",
    "aws": "aws",
    "android": "android", "firebase": "firebase",
    "algorithms": "algorithms", "algoritms": "algorithms",
    "data structure": "data_structures", "data structures": "data_structures",
    "competitive programming": "competitive_programming",
    "ui/ux": "ui_ux", "ui ux": "ui_ux", "figma": "figma",
}

# ============================================================
# RAW RESUME DATA
# ============================================================
RESUMES = [
    {"id": "01", "name": "Arjun Sharma",    "raw": "Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning"},
    {"id": "02", "name": "Priya Nair",      "raw": "JavaScrpit, Reacts, Node.JS, MongoDb, REST api, HTML/CSS"},
    {"id": "03", "name": "Rahul Gupta",     "raw": "Java, Spring Boot, MySql, Microservices, Docker, kubernates"},
    {"id": "04", "name": "Sneha Patel",     "raw": "Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib"},
    {"id": "05", "name": "Vikram Singh",    "raw": "C++, Algoritms, Data Structure, competitive programming, python"},
    {"id": "06", "name": "Ananya Krishnan", "raw": "javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD"},
    {"id": "07", "name": "Karan Mehta",     "raw": "Python, Sklearn, XGboost, feature engineering, SQL, tableau"},
    {"id": "08", "name": "Deepika Rao",     "raw": "Java, Android, Kotlin, Firebase, REST, UI/UX, figma"},
    {"id": "09", "name": "Aditya Kumar",    "raw": "Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest"},
    {"id": "10", "name": "Meera Iyer",      "raw": "python, R, statistics, ML, regression, clustering, Power-BI"},
]

# ============================================================
# RAW JD DATA
# ============================================================
JDS = [
    {
        "id": "JD-1",
        "company": "Kakao",
        "role": "ML Engineer",
        "raw": "Python, Machine Learning, Deep Learning, TensorFlow, PyTorch, SQL, Data Visualization, NLP, BERT, Feature Engineering, Statistics"
    },
    {
        "id": "JD-2",
        "company": "Naver",
        "role": "Backend Engineer",
        "raw": "Java, Spring Boot, MySQL, PostgreSQL, Microservices, Docker, Kubernetes, REST API, CI/CD, Redis"
    },
    {
        "id": "JD-3",
        "company": "Line",
        "role": "Frontend Engineer",
        "raw": "JavaScript, React, Vue, TypeScript, REST API, HTML/CSS, Node.js, GraphQL, Redux, Jest, AWS"
    },
]

# ============================================================
# STEP 1: SKILL NORMALIZATION
# ============================================================
def normalize_skills(raw_string):
    """
    1. Split on commas
    2. Lowercase each token
    3. Try multi-word alias match first, then single-token match
    4. Discard tokens not in SKILL_ALIASES
    """
    tokens = [t.strip().lower() for t in raw_string.split(",")]

    # Build sorted multi-word keys (longest first) for greedy matching
    multi_word_keys = sorted(
        [k for k in SKILL_ALIASES if " " in k],
        key=lambda x: len(x),
        reverse=True
    )

    normalized = []
    for token in tokens:
        matched = False

        # Try multi-word phrase match first
        for phrase in multi_word_keys:
            if phrase in token:
                normalized.append(SKILL_ALIASES[phrase])
                matched = True
                break

        # Fall back to exact single-token match
        if not matched:
            if token in SKILL_ALIASES:
                normalized.append(SKILL_ALIASES[token])
            # else: discard unknown token

    return normalized

# ============================================================
# STEP 2: DEDUPLICATION
# ============================================================
def deduplicate(skills_list):
    """Remove duplicate canonical skills, preserve first occurrence order."""
    seen = set()
    deduped = []
    for skill in skills_list:
        if skill not in seen:
            seen.add(skill)
            deduped.append(skill)
    return deduped

# ============================================================
# STEP 3: PROCESS ALL RESUMES
# ============================================================
processed_resumes = []
for resume in RESUMES:
    raw_normalized = normalize_skills(resume["raw"])
    deduped        = deduplicate(raw_normalized)
    processed_resumes.append({
        "id":     resume["id"],
        "name":   resume["name"],
        "skills": deduped
    })

# ============================================================
# STEP 4: BUILD SHARED VOCABULARY (alphabetically sorted)
# ============================================================
vocab_set = set()
for resume in processed_resumes:
    for skill in resume["skills"]:
        vocab_set.add(skill)

VOCAB = sorted(vocab_set)
vocab_index = {skill: i for i, skill in enumerate(VOCAB)}
V = len(VOCAB)

# ============================================================
# STEP 5: COMPUTE TF-IDF VECTORS FOR RESUMES
# ============================================================

# --- Document Frequency ---
df = {skill: 0 for skill in VOCAB}
for resume in processed_resumes:
    for skill in resume["skills"]:
        df[skill] += 1

N_DOCS = 10  # total resumes

# --- IDF ---
idf = {}
for skill in VOCAB:
    idf[skill] = math.log(N_DOCS / df[skill])   # ln(10 / df), no smoothing

# --- TF-IDF vectors ---
def build_tfidf_vector(skills):
    """
    TF = 1 / N  (after deduplication every skill appears exactly once)
    TF-IDF = TF * IDF
    """
    N = len(skills)
    vec = [0.0] * V
    for skill in skills:
        if skill in vocab_index:
            tf = 1.0 / N
            vec[vocab_index[skill]] = tf * idf[skill]
    return vec

for resume in processed_resumes:
    resume["tfidf"] = build_tfidf_vector(resume["skills"])

# ============================================================
# STEP 6: BUILD BINARY JD VECTORS
# ============================================================
def normalize_jd_skills(raw_string):
    """Same normalization pipeline as resumes (no TF-IDF, binary only)."""
    return deduplicate(normalize_skills(raw_string))

def build_jd_vector(skills):
    """Binary vector: 1 if skill in JD, 0 otherwise."""
    vec = [0.0] * V
    for skill in skills:
        if skill in vocab_index:
            vec[vocab_index[skill]] = 1.0
    return vec

processed_jds = []
for jd in JDS:
    jd_skills = normalize_jd_skills(jd["raw"])
    processed_jds.append({
        "id":      jd["id"],
        "company": jd["company"],
        "role":    jd["role"],
        "skills":  jd_skills,
        "vector":  build_jd_vector(jd_skills)
    })

# ============================================================
# STEP 7: COSINE SIMILARITY
# ============================================================
def cosine_similarity(a, b):
    """Cosine(A, B) = dot(A,B) / (|A| * |B|)"""
    dot   = sum(x * y for x, y in zip(a, b))
    mag_a = math.sqrt(sum(x * x for x in a))
    mag_b = math.sqrt(sum(y * y for y in b))
    if mag_a == 0 or mag_b == 0:
        return 0.0
    return dot / (mag_a * mag_b)

# ============================================================
# STEP 8: RANK TOP-3 CANDIDATES PER JD
# ============================================================
def get_top3(jd_vector, resumes):
    """
    Score every resume, sort descending by score,
    break ties alphabetically by candidate name.
    """
    scores = []
    for resume in resumes:
        sim = cosine_similarity(resume["tfidf"], jd_vector)
        scores.append((resume["name"], sim))

    # Sort: primary = score descending, secondary = name ascending (tie-break)
    scores.sort(key=lambda x: (-x[1], x[0]))
    return scores[:3]

# ============================================================
# STEP 9: PRINT INTERMEDIATE DEBUG INFO
# ============================================================
print("=" * 60)
print("INTERMEDIATE: NORMALIZED RESUME SKILLS")
print("=" * 60)
for r in processed_resumes:
    print(f"  [{r['id']}] {r['name']:20s} → {r['skills']}")

print()
print("=" * 60)
print(f"VOCABULARY ({V} terms, alphabetical)")
print("=" * 60)
print(VOCAB)

print()
print("=" * 60)
print("IDF VALUES")
print("=" * 60)
for skill in VOCAB:
    print(f"  {skill:30s}  df={df[skill]:2d}  idf={idf[skill]:.6f}")

print()
print("=" * 60)
print("TF-IDF VECTORS (non-zero entries only)")
print("=" * 60)
for r in processed_resumes:
    N = len(r["skills"])
    print(f"\n  [{r['id']}] {r['name']}  (N={N})")
    for skill in r["skills"]:
        idx = vocab_index[skill]
        print(f"      {skill:30s}  tf={1/N:.6f}  idf={idf[skill]:.6f}  tfidf={r['tfidf'][idx]:.6f}")

print()
print("=" * 60)
print("NORMALIZED JD SKILLS")
print("=" * 60)
for jd in processed_jds:
    print(f"  [{jd['id']}] {jd['company']:10s} → {jd['skills']}")

print()
print("=" * 60)
print("COSINE SIMILARITY SCORES")
print("=" * 60)
for jd in processed_jds:
    print(f"\n  {jd['id']} — {jd['company']} ({jd['role']})")
    scores = []
    for r in processed_resumes:
        sim = cosine_similarity(r["tfidf"], jd["vector"])
        scores.append((r["name"], sim))
    scores.sort(key=lambda x: (-x[1], x[0]))
    for name, score in scores:
        print(f"      {name:20s}  {score:.6f}")

# ============================================================
# STEP 10: FINAL OUTPUT
# ============================================================
print()
print("=" * 60)
print("FINAL RESULTS — TOP 3 PER JD")
print("=" * 60)
for jd in processed_jds:
    top3 = get_top3(jd["vector"], processed_resumes)
    print(f"\n{jd['id']} — {jd['company']} ({jd['role']})")
    result_str = ", ".join(f"{name}({score:.2f})" for name, score in top3)
    print(result_str)