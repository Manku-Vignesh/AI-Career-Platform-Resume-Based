jobs = [

    {
        "role":"Machine Learning Engineer",
        "skills":["python","machine learning","tensorflow"],
        "link":"https://www.linkedin.com/jobs/search/?keywords=machine%20learning%20engineer"
    },

    {
        "role":"Data Analyst",
        "skills":["python","sql","pandas"],
        "link":"https://www.linkedin.com/jobs/search/?keywords=data%20analyst"
    },

    {
        "role":"Cloud Engineer",
        "skills":["aws","docker","kubernetes"],
        "link":"https://www.linkedin.com/jobs/search/?keywords=cloud%20engineer"
    },

    {
        "role":"Backend Developer",
        "skills":["java","spring","sql"],
        "link":"https://www.linkedin.com/jobs/search/?keywords=backend%20developer"
    },

    {
        "role":"DevOps Engineer",
        "skills":["docker","ci/cd","kubernetes"],
        "link":"https://www.linkedin.com/jobs/search/?keywords=devops%20engineer"
    }

]


def recommend_jobs(user_skills):

    results = []

    for job in jobs:

        match = set(user_skills).intersection(job["skills"])

        if match:

            score = len(match)/len(job["skills"])

            results.append({
                "role":job["role"],
                "link":job["link"],
                "score":round(score*100,2)
            })

    results.sort(key=lambda x: x["score"], reverse=True)

    return results