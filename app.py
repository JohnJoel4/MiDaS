import torch, gradio as gr
import torch.nn.functional as F
from transformers import DPTImageProcessor,DPTForDepthEstimation
device="cuda" if torch.cuda.is_available() else "cpu"
processor=DPTImageProcessor.from_pretrained("Intel/dpt-hybrid-midas")
model=DPTForDepthEstimation.from_pretrained("Intel/dpt-hybrid-midas").to(device).eval()
def estimate(image):
    if image is None: return None
    image=image.convert("RGB"); inputs=processor(images=image,return_tensors="pt").to(device)
    with torch.inference_mode(): pred=model(**inputs).predicted_depth
    depth=F.interpolate(pred.unsqueeze(1),size=(image.height,image.width),mode="bicubic",align_corners=False).squeeze().cpu().numpy()
    depth=(depth-depth.min())/(depth.max()-depth.min()+1e-8)
    return (depth*255).astype("uint8")
gr.Interface(estimate,gr.Image(type="pil"),gr.Image(type="numpy",label="Relative depth map"),title="MiDaS Monocular Depth Estimation").launch()
