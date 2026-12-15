import hashlib
import json
import threading
import uuid
from pathlib import Path
from typing import Any, Callable

from app.core import config

BIREFNET_FILE = "birefnet/BiRefNet-general-bb_swin_v1_tiny-epoch_232.onnx"
SAM_BASE = "https://huggingface.co/onnx-community/sam2.1-hiera-base-plus-ONNX/resolve/bab18593f44e652f04cf18b60b3690f60e8996b0/onnx/"

MODELS: dict[str, dict] = {
    "subjectHq": {"name": "BiRefNet (subject and background)", "license": "MIT", "size": 224, "cpuOnly": True,
                  "files": {BIREFNET_FILE: ("https://github.com/ZhengPeng7/BiRefNet/releases/download/v1/BiRefNet-general-bb_swin_v1_tiny-epoch_232.onnx",
                                            "5600024376f572a557870a5eb0afb1e5961636bef4e1e22132025467d0f03333")}},
    "subject": {"name": "U2-Net (subject and background)", "license": "Apache-2.0", "size": 176,
                "files": {"u2net.onnx": ("https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2net.onnx",
                                         "8d10d2f3bb75ae3b6d527c77944fc5e7dcd94b29809d47a739a7a728a912b491")}},
    "people": {"name": "U2-Net human segmentation (people)", "license": "Apache-2.0", "size": 176,
               "files": {"u2net_human_seg.onnx": ("https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2net_human_seg.onnx",
                                                  "01eb6a29a5c4d8edb30b56adad9bb3a2a0535338e480724a213e0acfd2d1c73c")}},
    "sky": {"name": "Sky segmenter (U-2-Net, xiongzhu666)", "license": "MIT", "size": 176,
            "files": {"skyseg/skyseg.onnx": ("https://huggingface.co/JianyuanWang/skyseg/resolve/3ba8c6df1d9ba9ff26f637c7ba9568ac11a9aa7f/skyseg.onnx",
                                             "ab9c34c64c3d821220a2886a4a06da4642ffa14d5b30e8d5339056a089aa1d39")}},
    "depth": {"name": "Depth Anything V2 Small", "license": "Apache-2.0", "size": 99,
              "files": {"depth-anything-v2-small/model.onnx": ("https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/413ce838e669ab7dfc01a6a396bf3d4397286d7f/onnx/model.onnx",
                                                               "afb6a5c28f3b6bf1618c6e43f02073ef9dfdc70e937502d51603e57b0a1df10c")}},
    "objectsHq": {"name": "SAM 2.1 base plus (objects)", "license": "Apache-2.0", "size": 328, "cpuOnly": True,
                  "files": {
                      "sam2.1-hiera-base-plus/vision_encoder.onnx": (SAM_BASE + "vision_encoder.onnx", "6fd992cf796e6ad5a29f3b92a127f2ce33f7f320d63c8b3f02bf3775f5f692f4"),
                      "sam2.1-hiera-base-plus/vision_encoder.onnx_data": (SAM_BASE + "vision_encoder.onnx_data", "f8a5f1b14d02eb7ed3b3576ad6774b8ebcfef6cc20674d5f316d6144c60a08a5"),
                      "sam2.1-hiera-base-plus/prompt_encoder_mask_decoder.onnx": (SAM_BASE + "prompt_encoder_mask_decoder.onnx", "f39eeec20243ed1c8f2cd013812e77813d937ddbc800fa4bc703761adc7e63cd"),
                      "sam2.1-hiera-base-plus/prompt_encoder_mask_decoder.onnx_data": (SAM_BASE + "prompt_encoder_mask_decoder.onnx_data", "445cd3f72a218815db10e336f4f1c46a6eb2713a0160a85af5365134607f32a7"),
                  }},
    "objects": {"name": "SAM 2.1 tiny (objects)", "license": "Apache-2.0", "size": 155,
                "files": {
                    "sam2.1-hiera-tiny/vision_encoder.onnx": ("https://huggingface.co/onnx-community/sam2.1-hiera-tiny-ONNX/resolve/814a066640debee5a91e70aa401fb8e17e030503/onnx/vision_encoder.onnx",
                                                              "4f30aacd3aaefbca81a0b7fe4c1fc96345570ea0a6f80ced599493d1b3be2e8c"),
                    "sam2.1-hiera-tiny/vision_encoder.onnx_data": ("https://huggingface.co/onnx-community/sam2.1-hiera-tiny-ONNX/resolve/814a066640debee5a91e70aa401fb8e17e030503/onnx/vision_encoder.onnx_data",
                                                                   "e83df9866a5afe68ea7f0f721f18f65137fc3acbf0da1c74e946d363e09c69cc"),
                    "sam2.1-hiera-tiny/prompt_encoder_mask_decoder.onnx": ("https://huggingface.co/onnx-community/sam2.1-hiera-tiny-ONNX/resolve/814a066640debee5a91e70aa401fb8e17e030503/onnx/prompt_encoder_mask_decoder.onnx",
                                                                           "874414704c5d686db7d206a35f6e15d26563d50c8c4468fccc6739bd7e491dcf"),
                    "sam2.1-hiera-tiny/prompt_encoder_mask_decoder.onnx_data": ("https://huggingface.co/onnx-community/sam2.1-hiera-tiny-ONNX/resolve/814a066640debee5a91e70aa401fb8e17e030503/onnx/prompt_encoder_mask_decoder.onnx_data",
                                                                                "e9874d900dd4134ed60eab1e97910327c2419e0b2954485d8fd6e7f1a1470f47"),
                }},
    "remove": {"name": "LaMa inpainting (generative remove)", "license": "Apache-2.0", "size": 208,
               "files": {"lama_fp32.onnx": ("https://huggingface.co/Carve/LaMa-ONNX/resolve/c3c0c9e468934d62e79c329e35d82dd09ff8c444/lama_fp32.onnx",
                                            "1faef5301d78db7dda502fe59966957ec4b79dd64e16f03ed96913c7a4eb68d6")}},
    "upscale": {"name": "Real-ESRGAN x4plus (super resolution)", "license": "BSD-3-Clause", "size": 67,
                "files": {"realesrgan-x4plus.onnx": ("https://huggingface.co/skillsafe-ai/realesrgan-x4plus/resolve/107475e49b7d46412cc966481efccc3500955801/model.onnx",
                                                     "4851ec156207d271f5328605d0582eeb851e656227da8aca093ced9e60789291")}},
    "faces": {"name": "YuNet face detector and SFace recognizer (OpenCV Zoo)", "license": "MIT and Apache-2.0", "size": 39,
              "files": {
                  "yunet-face/face_detection_yunet_2023mar.onnx": ("https://huggingface.co/opencv/face_detection_yunet/resolve/3cc26e7f1014a5ee5d74a42acee58bafc9d0a310/face_detection_yunet_2023mar.onnx",
                                                                    "8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4"),
                  "sface/face_recognition_sface_2021dec.onnx": ("https://huggingface.co/opencv/face_recognition_sface/resolve/3d7082438a6e4551e840c9b2bb60b71e8da4b524/face_recognition_sface_2021dec.onnx",
                                                                "0ba9fbfa01b5270c96627c4ef784da859931e02f04419c829e83484087c34e79"),
              }},
    "parts": {"name": "MediaPipe selfie multiclass (hair, skin, clothes)", "license": "Apache-2.0", "size": 16,
              "files": {"selfie-multiclass/model.onnx": ("https://huggingface.co/senty-au/selfie_multiclass_256x256-ONNX/resolve/6db8421a7150ac20558f2c24675078eb3a1a04d0/onnx/model.onnx",
                                                         "35ec1ecd9ee7f85073c99c00020b7f6751b69506eeacf683bc8665f6117f85b0")}},
    "denoise": {"name": "SCUNet real-world denoiser (Kai Zhang et al.)", "license": "Apache-2.0 (SCUNet), MIT (KAIR weights)", "size": 77,
                "files": {
                    "scunet/scunet_color_real_psnr.onnx": ("https://huggingface.co/Heliosoph/scunet-onnx/resolve/6d11417ee2fbcc73783c502a238ac115097754fe/scunet_color_real_psnr.onnx",
                                                           "231be201ab413dbc999d7951caa9844846b93a12a40a41e037d6b5888ed4e88c"),
                    "scunet/scunet_color_real_psnr.onnx.data": ("https://huggingface.co/Heliosoph/scunet-onnx/resolve/6d11417ee2fbcc73783c502a238ac115097754fe/scunet_color_real_psnr.onnx.data",
                                                                "98825ea1210b641c71e5f052f582c70c49fd44b35387ebe2c034268c17df3feb"),
                }},
    "instances": {"name": "Mask R-CNN v2 (each person apart, torchvision)", "license": "BSD-3-Clause weights, Apache-2.0 export", "size": 186,
                  "files": {"maskrcnn-v2/model.onnx": ("https://huggingface.co/onnxmodelzoo/maskrcnn_resnet50_fpn_v2_Opset17/resolve/18d7fc231681c8af252bb38180fc98ba638f0b57/maskrcnn_resnet50_fpn_v2_Opset17.onnx",
                                                       "3fdaa47d81ac27d91b7c9353334c9276255722204f96939dfcbee4d4277fc6e0")}},
    "search": {"name": "SigLIP base (search by description, Google)", "license": "Apache-2.0", "size": 213,
               "files": {
                   "siglip-base/vision_model_quantized.onnx": ("https://huggingface.co/Xenova/siglip-base-patch16-224/resolve/4649052661e53c7000355844105f8a1792088239/onnx/vision_model_quantized.onnx",
                                                               "ef14a954f3d57e1806666432bd9785004c1dc27100aa260eee0cb0f10a5de058"),
                   "siglip-base/text_model_quantized.onnx": ("https://huggingface.co/Xenova/siglip-base-patch16-224/resolve/4649052661e53c7000355844105f8a1792088239/onnx/text_model_quantized.onnx",
                                                             "ad0329b1f35acc66d8953ff2559ce358da8eb0a7011794cf951523d63a4dbce2"),
                   "siglip-base/tokenizer.json": ("https://huggingface.co/Xenova/siglip-base-patch16-224/resolve/4649052661e53c7000355844105f8a1792088239/tokenizer.json",
                                                  "4a17c975210be5ab4c36b47d8dae4eefb866dbfb1e676e394aad85dc30a3ae08"),
               }},
}

CHOICES: dict[str, tuple[str, ...]] = {"subject": ("subjectHq", "subject"), "objects": ("objectsHq", "objects")}
FAMILY = {m: f for f, ms in CHOICES.items() for m in ms}
SAM_DIRS = {"objectsHq": "sam2.1-hiera-base-plus", "objects": "sam2.1-hiera-tiny"}

_lock = threading.RLock()
_sessions: dict[str, Any] = {}
_downloading: set[str] = set()
_download_locks: dict[str, threading.Lock] = {}
PROVIDERS = ("CoreMLExecutionProvider", "DmlExecutionProvider", "CUDAExecutionProvider", "CPUExecutionProvider")


class ModelMissing(Exception):
    def __init__(self, model: str):
        model = CHOICES.get(model, (model,))[0]
        spec = MODELS[model]
        choices = CHOICES.get(FAMILY.get(model, ""), (model,))
        small = "".join(f" The smaller {MODELS[c]['name']} ({MODELS[c]['size']} MB, model \"{c}\") also works." for c in choices[1:])
        super().__init__(f"{spec['name']} is not installed yet ({spec['size']} MB, {spec['license']}).{small} Install it in Preferences, or call run_command with {{\"command\": \"ai.download\", \"params\": {{\"model\": \"{model}\", \"wait\": true}}}} once; if that fails, do the edit without this mask (the colour mixer or a gradient mask) rather than retrying.")
        self.model = model
        self.choices = list(choices)


def path(name: str) -> Path:
    return config.models_dir() / name


def _sidecar(name: str) -> Path:
    target = path(name)
    return target.with_suffix(target.suffix + ".json")


def _file_ok(name: str, sha: str) -> bool:
    target = path(name)
    try:
        if not target.is_file() or target.stat().st_size <= 1024:
            return False
        return json.loads(_sidecar(name).read_text()).get("sha256") == sha
    except (OSError, ValueError, AttributeError):
        return False


def ready(model: str) -> bool:
    spec = MODELS.get(model)
    if not spec:
        return False
    return all(_file_ok(n, sha) for n, (_, sha) in spec["files"].items())


def best(model: str) -> str | None:
    return next((m for m in CHOICES.get(FAMILY.get(model, model), (model,)) if ready(m)), None)


def usable(model: str) -> bool:
    return best(model) is not None


def require(model: str) -> str:
    found = best(model)
    if found is None:
        raise ModelMissing(model)
    return found


def _role(model: str) -> dict:
    family = FAMILY.get(model)
    if family is None:
        return {}
    return {"for": family, "recommended": CHOICES[family][0] == model}


def catalogue() -> list[dict]:
    return [{"id": k, "name": v["name"], "license": v["license"], "sizeMB": v["size"], "ready": ready(k), "downloading": k in _downloading, **_role(k)} for k, v in MODELS.items()]


def _model_lock(model: str) -> threading.Lock:
    with _lock:
        return _download_locks.setdefault(model, threading.Lock())


def download(model: str, progress: Callable | None = None) -> dict:
    with _model_lock(model):
        _downloading.add(model)
        try:
            _fetch(model, progress)
        finally:
            _downloading.discard(model)
    return {"model": model, "ready": ready(model)}


def _fetch(model: str, progress: Callable | None) -> None:
    spec = MODELS[model]
    files = list(spec["files"].items())
    for i, (name, (url, sha)) in enumerate(files):
        if _file_ok(name, sha):
            continue
        step = (lambda got, total, i=i: progress(i * 1000 + int(1000 * got / total), len(files) * 1000, f"Downloading {spec['name']}")) if progress is not None else None
        _fetch_file(name, url, sha, spec["license"], step, progress)


def _fetch_file(name: str, url: str, sha: str, license_: str, step: Callable | None, progress: Callable | None) -> None:
    import httpx
    target = path(name)
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_suffix(f"{target.suffix}.{uuid.uuid4().hex}.download")
    digest = hashlib.sha256()
    try:
        with httpx.stream("GET", url, follow_redirects=True, timeout=120) as r:
            r.raise_for_status()
            total = int(r.headers.get("content-length", 0))
            got = 0
            with tmp.open("wb") as out:
                for chunk in r.iter_bytes(1 << 20):
                    if progress is not None and getattr(progress, "cancelled", False):
                        raise InterruptedError("Cancelled")
                    out.write(chunk)
                    digest.update(chunk)
                    got += len(chunk)
                    if step is not None and total:
                        step(got, total)
        if digest.hexdigest() != sha:
            raise ValueError(f"Checksum mismatch for {name}: the download was discarded")
        _sidecar(name).unlink(missing_ok=True)
        tmp.replace(target)
        _sidecar(name).write_text(json.dumps({"url": url, "sha256": sha, "license": license_}))
    finally:
        tmp.unlink(missing_ok=True)


def providers() -> list[str]:
    import onnxruntime as ort
    have = ort.get_available_providers()
    return [p for p in PROVIDERS if p in have] or ["CPUExecutionProvider"]


def in_window() -> bool:
    """formlit for Android has no ONNX Runtime in Python; its window runs the models (window_infer)."""
    from app.core import android_guard, config
    return config.is_android() and not android_guard.available("onnxruntime")


def session(key: str, file: str, model: str | None = None):
    with _lock:
        s = _sessions.get(key)
        if s is None and in_window():
            from app.ai import window_infer
            s = _sessions[key] = window_infer.Session(file)
        if s is None:
            import onnxruntime as ort
            opts = ort.SessionOptions()
            opts.enable_cpu_mem_arena = False
            cpu_only = MODELS.get(model or key, {}).get("cpuOnly")
            s = ort.InferenceSession(str(path(file)), opts, providers=["CPUExecutionProvider"] if cpu_only else providers())
            _sessions[key] = s
            while len(_sessions) > 3:
                _sessions.pop(next(iter(_sessions)))
        return s
