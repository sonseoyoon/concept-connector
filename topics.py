def extract_topics_from_paper(paper):
    topics = set()
    for concept in paper.get("concepts", []):
        name = concept.get("display_name")
        if name:
            topics.add(name.lower())
    return topics
