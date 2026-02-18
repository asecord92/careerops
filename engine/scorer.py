import string

def score_bullets(job_description, bullets):
    """
    Takes a job description string and a list of bullet dictoinaris. 
    Returns the bullet sorted by relevance score.
    """
    jd_lower = job_description.lower()
    
    translator= str.maketrans('', '', string.punctuation)
    cleaned= jd_lower.translate(translator)

    words = set (cleaned.split())

    results = []

    for bullet in bullets:
        matches = 0

        for tag in bullet ["tags"]:
            if " " in tag: 
                if tag in cleaned:
                    matches += 1
            else:
                if tag in words:
                    matches += 1
        final_score = matches + (bullet["impact"] / 10)
        results.append({
            "text": bullet["text"],
            "matches": matches,
            "impact": bullet["impact"],
            "final_score": final_score
        })
    results.sort(key=lambda r: r["final_score"], reverse=True)
    return results


