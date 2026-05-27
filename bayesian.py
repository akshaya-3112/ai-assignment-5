from pgmpy.models import BayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

model = BayesianNetwork([
    ('Cloudy', 'Rain'),
    ('Rain', 'WetGrass')
])

cpd_cloudy = TabularCPD(
    variable='Cloudy',
    variable_card=2,
    values=[[0.5], [0.5]]
)

cpd_rain = TabularCPD(
    variable='Rain',
    variable_card=2,
    values=[
        [0.8, 0.2],
        [0.2, 0.8]
    ],
    evidence=['Cloudy'],
    evidence_card=[2]
)

cpd_wetgrass = TabularCPD(
    variable='WetGrass',
    variable_card=2,
    values=[
        [0.9, 0.1],
        [0.1, 0.9]
    ],
    evidence=['Rain'],
    evidence_card=[2]
)

model.add_cpds(
    cpd_cloudy,
    cpd_rain,
    cpd_wetgrass
)

print(model.check_model())

inference = VariableElimination(model)

result = inference.query(variables=['Rain'])

print(result)
