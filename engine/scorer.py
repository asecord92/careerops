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
        match_count = 0

        for tag in bullet["tags"]:
            if tag in words:
                match_count += 1
        
        results.append({
            "text": bullet["text"],
            "matches": match_count
        })
    return results


