# pagine = ["copertina", "d1", "r1", "d2", "r2", "d3", "r3"]

# # print(pagine[0])
# # print(pagine[-1])
# # print(pagine[-4:])

pagine = ["copertina", "d1", "r1", "d2", "r2", "d3", "r3"]

copertina = pagine[0]       # "copertina" (un testo)
ultime = pagine[-4:]        # ["d2", "r2", "d3", "r3"] (una lista)
finestra = [copertina] + ultime
print(finestra)