B = "https://maththinkingcoach.org/"
# slug -> title
POSTS = {
 "ten-math-problems-every-citizen-should": "Ten Math Problems Every Citizen Should Be Able to Work Through",
 "the-desmos-portal": "The Desmos Portal", "the-ted-ed-portal": "The TED-Ed Portal", "the-brilliant-portal": "The Brilliant Portal",
 "the-youcubed-portal": "The youcubed Portal",
 "youcubed-task-8-data-talks": "youcubed Task 8: Data Talks", "youcubed-task-7-36-fences": "youcubed Task 7: 36 Fences",
 "youcubed-task-6-taxicab": "youcubed Task 6: Taxicab", "youcubed-task-5-the-painted-cube": "youcubed Task 5: The Painted Cube",
 "youcubed-task-4-squares-to-stairs": "youcubed Task 4: Squares to Stairs", "youcubed-task-3-how-close-to-100": "youcubed Task 3: How Close to 100?",
 "youcubed-task-2-number-talk-18-5": "youcubed Task 2: Number Talk, 18 × 5", "youcubed-task-1-four-4s": "youcubed Task 1: Four 4s",
 "pillar-1-estimation": "Pillar 1: Estimation", "pillar-2-statistics": "Pillar 2: Statistics", "pillar-3-probability": "Pillar 3: Probability",
 "pillar-4-prediction": "Pillar 4: Prediction", "pillar-5-optimization": "Pillar 5: Optimization", "pillar-6-algorithms": "Pillar 6: Algorithms",
 "pillar-7-decision-analysis": "Pillar 7: Decision Analysis", "pillar-8-game-theory": "Pillar 8: Game Theory",
 "the-math-schools-skip": "The Ted Dintersmith Portal",
 "when-99-accurate-means-about-9-likely": "When 99% Accurate Means About 9% Likely",
 "multiplication-facts-protocol-for": "Multiplication Facts Protocol for Dyslexic High Schoolers",
 "the-penny-that-beat-10000": "The Penny That Beat $10,000",
 "ai-in-2027-are-we-preparing-students": "AI in 2027: Are We Preparing Students for the World They Will Inherit?",
 "three-tools-for-thinking-with-ai": "Three Tools for Thinking with AI", "thinking-with-ai": "Thinking with AI",
 "whats-our-problem-changing-course": "What's Our Problem? Part 12: Changing Course",
 "whats-our-problem-how-to-conquer-a-society": "What's Our Problem? Part 11: How to Conquer a Society",
 "whats-our-problem-the-digital-cudgel": "What's Our Problem? Part 10: The Digital Cudgel",
 "whats-our-problem-how-to-conquer-a-college": "What's Our Problem? Part 9: How to Conquer a College",
 "whats-our-problem-the-tale-of-king-mustache": "What's Our Problem? Part 8: The Tale of King Mustache",
 "whats-our-problem-social-justice-high-and-low": "What's Our Problem? Part 7: Social Justice, High and Low",
 "whats-our-problem-rise-of-the-red-golem": "What's Our Problem? Part 6: Rise of the Red Golem",
 "whats-our-problem-the-downward-spiral": "What's Our Problem? Part 5: The Downward Spiral",
 "whats-our-problem-politics-on-the-ladder": "What's Our Problem? Part 4: Politics on the Ladder",
 "whats-our-problem-the-liberal-games": "What's Our Problem? Part 3: The Liberal Games",
 "whats-our-problem-the-ladder": "What's Our Problem? Part 2: The Ladder",
 "whats-our-problem-the-big-picture": "What's Our Problem? Part 1: The Big Picture",
 "the-tim-urban-portal": "The Tim Urban Portal: What's Our Problem?",
 "the-dunning-kruger-effect": "The Dunning-Kruger Effect", "how-do-we-decide-what-is-true": "How Do We Know What's True?",
 "the-satpsat-portal": "The SAT/PSAT Portal", "the-ixl-portal": "The IXL Portal", "the-ged-portal": "The GED Portal",
 "the-khan-academy-portal": "The Khan Academy Portal", "test-readiness": "Test Readiness", "sat": "SAT Math",
 "ged-math-khan-academy-practice-guide": "GED Math: Khan Academy Practice Guide", "ged-math": "GED Math",
 "sat-math": "SAT Math Skill Map",
 "circles": "Circles", "right-triangles-and-trigonometry": "Right triangles and trigonometry",
 "lines-angles-and-triangles": "Lines, angles, and triangles", "area-and-volume": "Area and volume",
 "evaluating-statistical-claims-observational": "Evaluating statistical claims: observational studies and experiments",
 "inference-from-sample-statistics": "Inference from sample statistics and margin of error",
 "probability-and-conditional-probability": "Probability and conditional probability",
 "two-variable-data-models-and-scatterplots": "Two-variable data: models and scatterplots",
 "one-variable-data-distributions-and": "One-variable data: distributions and measures of center and spread",
 "percentages": "Percentages", "ratios-rates-proportional-relationships": "Ratios, rates, proportional relationships, and units",
 "nonlinear-functions": "Nonlinear functions",
 "nonlinear-equations-in-one-variable": "Nonlinear equations in one variable and systems of equations in two variables",
 "equivalent-expressions": "Equivalent expressions", "linear-inequalities-in-one-or-two": "Linear inequalities in one or two variables",
 "systems-of-two-linear-equations-in": "Systems of two linear equations in two variables",
 "linear-equations-in-two-variables": "Linear equations in two variables", "linear-functions": "Linear functions",
 "skill-of-the-week-linear-equations": "Linear equations in one variable",
}

# Posts that sit on a ring: (route id, ring) -> [slugs]. SAT skill posts are tagged "SAT".
RING_POSTS = {
 ("Estimation", 1): ["youcubed-task-1-four-4s", "youcubed-task-2-number-talk-18-5", "multiplication-facts-protocol-for"],
 ("Estimation", 3): ["pillar-1-estimation"],
 ("Proportion", 3): ["ratios-rates-proportional-relationships"],
 ("Money", 2): ["percentages"],
 ("Money", 3): ["the-penny-that-beat-10000"],
 ("Linear", 2): ["skill-of-the-week-linear-equations", "linear-equations-in-two-variables", "linear-functions"],
 ("Linear", 3): ["systems-of-two-linear-equations-in", "two-variable-data-models-and-scatterplots", "pillar-4-prediction"],
 ("Linear", 4): ["linear-inequalities-in-one-or-two"],
 ("Change", 1): ["youcubed-task-4-squares-to-stairs", "youcubed-task-5-the-painted-cube", "the-penny-that-beat-10000"],
 ("Change", 2): ["pillar-5-optimization"],
 ("Change", 3): ["equivalent-expressions"],
 ("Change", 4): ["nonlinear-functions", "nonlinear-equations-in-one-variable"],
 ("Shape", 1): ["youcubed-task-3-how-close-to-100", "youcubed-task-7-36-fences"],
 ("Shape", 2): ["area-and-volume"],
 ("Shape", 3): ["lines-angles-and-triangles"],
 ("Shape", 4): ["right-triangles-and-trigonometry", "circles"],
 ("Algorithms", 1): ["youcubed-task-6-taxicab", "pillar-6-algorithms"],
 ("Probability", 2): ["pillar-3-probability"],
 ("Probability", 3): ["when-99-accurate-means-about-9-likely"],
 ("Probability", 4): ["probability-and-conditional-probability", "pillar-7-decision-analysis"],
 ("Probability", 5): ["pillar-8-game-theory"],
 ("Statistics", 1): ["youcubed-task-8-data-talks"],
 ("Statistics", 3): ["pillar-2-statistics", "inference-from-sample-statistics", "evaluating-statistical-claims-observational", "how-do-we-decide-what-is-true"],
 ("Statistics", 4): ["one-variable-data-distributions-and"],
}
SAT = {"circles","right-triangles-and-trigonometry","lines-angles-and-triangles","area-and-volume","evaluating-statistical-claims-observational",
 "inference-from-sample-statistics","probability-and-conditional-probability","two-variable-data-models-and-scatterplots",
 "one-variable-data-distributions-and","percentages","ratios-rates-proportional-relationships","nonlinear-functions",
 "nonlinear-equations-in-one-variable","equivalent-expressions","linear-inequalities-in-one-or-two","systems-of-two-linear-equations-in",
 "linear-equations-in-two-variables","linear-functions","skill-of-the-week-linear-equations"}

# Shelves shared by every route
SHELVES = [
 ("The ideas behind the map", "Why these routes, and what every citizen should be able to do.",
  ["the-math-schools-skip", "ten-math-problems-every-citizen-should", "the-youcubed-portal"]),
 ("Thinking Habits", "Habits of mind that travel every route.",
  ["the-tim-urban-portal", "the-dunning-kruger-effect", "how-do-we-decide-what-is-true"] +
  [s for s in POSTS if s.startswith("whats-our-problem-")][::-1]),
 ("Thinking with AI", "How to use AI as a thinking partner, the idea behind every ring's coach prompt.",
  ["thinking-with-ai", "three-tools-for-thinking-with-ai", "ai-in-2027-are-we-preparing-students"]),
 ("Tools", "The free platforms the rings link to.",
  ["the-khan-academy-portal", "the-desmos-portal", "the-brilliant-portal", "the-ted-ed-portal", "the-youcubed-portal"]),
 ("Test Readiness", "A resource shelf: SAT, PSAT, and GED practice. Each SAT skill post also sits on its ring.",
  ["test-readiness", "the-satpsat-portal", "sat", "sat-math", "the-ged-portal", "ged-math", "ged-math-khan-academy-practice-guide", "the-ixl-portal"]),
]

def check():
    placed = set(s for v in RING_POSTS.values() for s in v) | set(s for _, _, v in SHELVES for s in v)
    missing = [s for s in POSTS if s not in placed]
    unknown = [s for s in placed if s not in POSTS]
    return len(POSTS), missing, unknown

if __name__ == "__main__":
    print(check())
