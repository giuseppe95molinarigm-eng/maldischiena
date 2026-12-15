import mediapipe as mp, glob, os, json
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision
opts=vision.PoseLandmarkerOptions(base_options=mpt.BaseOptions(model_asset_path='models/pose.task'),
    output_segmentation_masks=True, num_poses=1, min_pose_detection_confidence=0.3)
det=vision.PoseLandmarker.create_from_options(opts)
import numpy as np
res={}
for f in sorted(glob.glob('ph/*.jpg')):
    img=mp.Image.create_from_file(f)
    r=det.detect(img)
    W,H=img.width,img.height
    if not r.pose_landmarks:
        res[os.path.basename(f)]=None; print("NONE",f); continue
    lm=r.pose_landmarks[0]
    xs=[p.x for p in lm]; ys=[p.y for p in lm]
    m=np.squeeze(r.segmentation_masks[0].numpy_view())
    ys_m,xs_m=np.where(m>0.5)
    seg=[float(xs_m.min()/W),float(ys_m.min()/H),float(xs_m.max()/W),float(ys_m.max()/H)] if len(xs_m) else None
    res[os.path.basename(f)]={"lm":[min(xs),min(ys),max(xs),max(ys)],"seg":seg,"size":[W,H]}
json.dump(res,open('boxes.json','w'),indent=0)
print(len(res))
