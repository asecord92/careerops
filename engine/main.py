from engine.scorer import score_bullets
from engine.bullet_library import BULLET_LIBRARY
import time


jd = "We are seeking a healthcare program manager with research operations and data support."
results = score_bullets(jd, BULLET_LIBRARY)

print("\n--- RESULTS ---")
for r in results:
    print(f'{r["final_score"]} | matches: {r["matches"]} | {r["text"]}')
