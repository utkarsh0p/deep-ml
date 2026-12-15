def scores(movies, taste):
    score = []
    for j in range(len(movies)):
        t = 0;
        for i in range(len(taste)):
            t += movies[j][i] * taste[i]
        score.append(t)
    return score