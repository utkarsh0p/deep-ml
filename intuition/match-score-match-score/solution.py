def match(taste, movie):
    like = 0
    for i in range(len(taste)):
        like += taste[i]*movie[i]
    return like
