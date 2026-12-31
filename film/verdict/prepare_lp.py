"""Convert the LivePortrait custom trilinear sampling operator into standard ONNX opset 20."""
from pathlib import Path
import os,onnx
folder=Path(os.environ.get('LP','/dev/shm/lp'))
model=onnx.load(str(folder/'generator.onnx'))
assert model.opset_import[0].version==20
nodes=[n for n in model.graph.node if n.op_type=='GridSample3D']
assert len(nodes)==2
for n in nodes:
    opts={a.name:onnx.helper.get_attribute_value(a) for a in n.attribute}
    assert opts==dict(mode=b'linear',align_corners=0,padding_mode=b'zeros')
    n.op_type='GridSample'
onnx.save(model,str(folder/'gen.onnx'))
