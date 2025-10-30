s1 = {2, 4, 7}
s2 = {'t', 'a', 'p'}
s3 = list(zip(s1, s2))
print(s3,"\n")
Ilst1 = [400, 300, 200, 100]
Ilst2 = [10, 20, 30, 40]
for x, y in zip(Ilst1[::-1], Ilst2):
    print(x, y)
stoks = ['reliens', 'infosis', 'tcs']
prics = [26743, 100000000, 687262462]
neu_dikt = {stoks: prics for stoks,
            prics in zip(stoks, prics)}
print('\n{}'.format(neu_dikt))