from model.model import Model

model = Model()
print("numero di nodi", model.get_numNodi())
model.buildGraph(1)
print("numero di nodi", model.get_numNodi())