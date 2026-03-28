# maya
#from maya import cmds

# popolo
import popolo

# built-in
import json
import uuid


# domino 1에서는 이곳에 컴포넌트의 정보값, 기본 attribute를 저장하여 component 하위의 모듈에서 활용할 수 있도록 했습니다.
# 현재 버전의 popolo에서는 domino 1과 비슷한 구조를 목표로 하고 있기에 이를 참고합니다.

attributes = {
    "component": {"type": "string"},
    "name": {"type": "string"},
    "side": {"type": "string"},
    "index": {"type": "long"},
    "RGB_ik": {"type": "float3"},
    "RGB_fk": {"type": "float3"},
    "color_ik": {"type": "long", "minValue": 0, "maxValue": 31},
    "color_fk": {"type": "long", "minValue": 0, "maxValue": 31}
}
values = {
    "componentID": str(uuid.uuid4()),
    "ref_index": -1
}











