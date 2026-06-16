lab = [
  [ 1, 1, 1, 1, 0, 1, 1, 1, 1],
  [-2, 0, 0,-1, 0, 1, 0, 1, 0],
  [ 1, 1, 0, 1, 1, 1, 0, 1, 0],
  [ 0, 1, 0,-1, 0, 0, 0,-1, 0],
  [ 1, 1, 1, 1, 1, 1, 1, 1, 0],
  [-1, 0, 0, 0, 0, 0, 0, 1, 1],
  [ 1, 1, 1, 1,-1, 1, 1, 1, 0],
  [ 1, 0, 0, 1, 0, 1, 0, 1, 0],
  [ 1, 1,-1, 1, 1, 1, 0, 1, 1]
]

def imprimeOriginal(mat):
  print ("--Laberinto Original--")
  for fil in mat:
    print(fil)
  print()


def imprimePaso(mat):
  print("---------")
  for fil in mat:
    print(fil)
  print()



def valido(lab, res, f, c,vidaAC):
  if f < 0 or f >= len(lab):
    return False
  if c < 0 or c >= len(lab[0]):
    return False
  if lab[f][c] == 0:
    return False
  if res[f][c] == 1:    
    return False
  
  if lab[f][c] == -1:
    vidaAC -= 1
  if lab[f][c] == -2:
    vidaAC -= 2
    return vidaAC >= 0

  return True


def sollab(lab, res, f, c,vidaAC):
  
  if not valido(lab, res, f, c,vidaAC):
    return False
  
  if lab[f][c] == -1:
    vidaAC -= 1 
  elif lab[f][c] == -2:
    vidaAC -= 2
  
  res[f][c] = 1
  imprimePaso(res)
  print("Vida Restante: {}".format(vidaAC))
  
  if f == 0 and c == 0:
    return True

  for df, dc in [(1, 0), (0, 1), (-1, -1), (0, -1)]:
    if sollab(lab, res, f + df, c + dc, vidaAC):
      return True

  res[f][c] = 0
  return False



filas = len(lab)
cols = len(lab[0])

res = [[0] * cols for _ in range(filas)]

imprimeOriginal(lab)

if sollab(lab, res, 8, 0, 3):
  print("El raton salió del laberinto")
  imprimePaso(res)
else:
  print("El raton No salió del laberinto")
