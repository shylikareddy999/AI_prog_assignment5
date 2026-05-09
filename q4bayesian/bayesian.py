from pgmpy.models import BayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

model = BayesianNetwork([
    ('Rain', 'Traffic'),
    ('Accident', 'Traffic')
])

cpd_rain = TabularCPD(
    variable='Rain',
    variable_card=2,
    values=[[0.7], [0.3]]
)

cpd_accident = TabularCPD(
    variable='Accident',
    variable_card=2,
    values=[[0.8], [0.2]]
)

cpd_traffic = TabularCPD(
    variable='Traffic',
    variable_card=2,
    values=[
        [0.9, 0.6, 0.5, 0.1],
        [0.1, 0.4, 0.5, 0.9]
    ],
    evidence=['Rain', 'Accident'],
    evidence_card=[2, 2]
)

model.add_cpds(cpd_rain, cpd_accident, cpd_traffic)

print("Model Validity:", model.check_model())

print("\nBayesian Network Tools:")
tools = [
    "pgmpy",
    "BayesiaLab",
    "GeNIe",
    "Netica",
    "Hugin"
]

for t in tools:
    print(t)

inference = VariableElimination(model)

result = inference.query(
    variables=['Traffic'],
    evidence={'Rain': 1}
)

print("\nInference Result:")
print(result)