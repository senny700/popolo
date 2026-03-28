# maya
#from maya import cmds

# popolo
import popolo
from popolo import component


attributes = component.attributes
values = component.values

attributes.update({
    "origin_ctl_count": {"type": "long", "minValue": 0},
    "origin_ctl_size": {"type": "float", "minValue": 0}
})
values.update({
    "origin_ctl_count": 2,
    "origin_ctl_size": 1
})


print(attributes)
print(values)

