#!/usr/bin/env python3
"""Face-tracked vertical reframing (offline): OpenCV DNN or Haar cascades.

Detects faces on sampled frames, builds a smoothed crop-center trajectory
(so the 9:16 window follows the speaker instead of jittering or cutting
across scene changes), and renders a 1080x1920 clip. If no face is ever
detected it falls back to a centered crop and says so — check the log line.

Detectors:
  dnn   ResNet-SSD face detector (Caffe .prototxt + .caffemodel pair).
        Default model dir: <repo>/.newgen/opencv_face_caffe/ (official model
        cloned from github.com/opencv/opencv_3rdparty branch
        dnn_samples_face_detector_20170830; see scripts/install_newgen.sh).
        More accurate than Haar on small/angled faces.
  haar  Built-in Haar cascade (always available, less accurate).
  auto  DNN if its files exist, else Haar (default).

This is the lightweight counterpart to MediaPipe/YOLO tracking
(AutoClip/OpenShorts). For multi-speaker auto-switching use those tools.
Note: when several faces are present the largest face drives the crop —
verify framing on multi-person shots.

Examples:
  python scripts/auto_reframe.py interview.mp4 -o interview_9x16.mp4
  python scripts/auto_reframe.py interview.mp4 -o out.mp4 --start 83 --duration 35 --detector dnn
"""
import argparse, shutil, subprocess, sys
from pathlib import Path


def ffmpeg_exe():
    if shutil.which("ffmpeg"):
        return shutil.which("ffmpeg")
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def smooth(xs, alpha=0.35):
    """Exponential smoothing + one median pass to kill single-frame jumps."""
    if not xs:
        return xs
    out = [xs[0]]
    for x in xs[1:]:
        out.append(alpha * x + (1 - alpha) * out[-1])
    med = out[:]
    for i in range(1, len(out) - 1):
        med[i] = sorted(out[i - 1:i + 2])[1]
    return med


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input")
    ap.add_argument("-o", "--output", required=True)
    ap.add_argument("--start", type=float, default=0.0, help="seconds into source")
    ap.add_argument("--duration", type=float, default=None, help="seconds (default: to end)")
    ap.add_argument("--width", type=int, default=1080)
    ap.add_argument("--height", type=int, default=1920)
    ap.add_argument("--detect-every", type=int, default=15, help="detect faces every N frames")
    ap.add_argument("--detector", choices=["auto", "dnn", "haar"], default="auto")
    ap.add_argument("--model-dir", default=None,
                    help="DNN model dir (default: <repo>/.newgen/opencv_face_caffe)")
    args = ap.parse_args()

    src = Path(args.input)
    if not src.exists():
        sys.exit(f"ERROR: file not found: {src}")

    import cv2
    repo_root = Path(__file__).resolve().parent.parent
    model_dir = Path(args.model_dir) if args.model_dir else repo_root / ".newgen/opencv_face_caffe"
    proto = model_dir / "res10_300x300_ssd_iter_140000.prototxt"
    caffe = model_dir / "res10_300x300_ssd_iter_140000.caffemodel"
    have_dnn = proto.exists() and caffe.exists()
    mode = args.detector
    if mode == "auto":
        mode = "dnn" if have_dnn else "haar"
    dnn_net, face_cascade = None, None
    if mode == "dnn":
        if not have_dnn:
            sys.exit(f"ERROR: DNN model files not found in {model_dir} "
                     "(clone opencv_3rdparty branch dnn_samples_face_detector_20170830 "
                     "there; see scripts/install_newgen.sh) — or use --detector haar")
        dnn_net = cv2.dnn.readNetFromCaffe(str(proto), str(caffe))
    else:
        cascade_path = Path(cv2.data.haarcascades) / "haarcascade_frontalface_default.xml"
        face_cascade = cv2.CascadeClassifier(str(cascade_path))
        if face_cascade.empty():
            sys.exit(f"ERROR: Haar cascade not found at {cascade_path}")

    def detect_largest_face(frame):
        """Return (x, y, w, h) of the largest detected face, or None."""
        if dnn_net is not None:
            hh, ww = frame.shape[:2]
            blob = cv2.dnn.blobFromImage(frame, 1.0, (300, 300), (104.0, 177.0, 123.0),
                                         swapRB=False, crop=False)
            dnn_net.setInput(blob)
            det = dnn_net.forward()
            best = None
            for i in range(det.shape[2]):
                if float(det[0, 0, i, 2]) > 0.5:
                    x1, y1, x2, y2 = (det[0, 0, i, 3:7] * [ww, hh, ww, hh]).astype(int)
                    if best is None or (x2 - x1) * (y2 - y1) > best[2] * best[3]:
                        best = (int(x1), int(y1), int(x2 - x1), int(y2 - y1))
            return best
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
        if len(faces):
            return tuple(int(v) for v in max(faces, key=lambda f: f[2] * f[3]))
        return None

    cap = cv2.VideoCapture(str(src))
    if not cap.isOpened():
        sys.exit("ERROR: OpenCV could not open the source")
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    start_f = int(args.start * fps)
    end_f = int((args.start + args.duration) * fps) if args.duration else None
    cap.set(cv2.CAP_PROP_POS_FRAMES, start_f)

    # 9:16 crop window inside the source frame
    win_w = int(H * args.width / args.height)
    win_w = min(win_w, W)

    frames, centers, idxs = [], [], []
    fi = start_f
    while True:
        ok, frame = cap.read()
        if not ok or (end_f is not None and fi > end_f):
            break
        frames.append(frame)
        if (fi - start_f) % max(1, args.detect_every) == 0:
            best = detect_largest_face(frame)
            if best is not None:
                x, y, w, h = best
                centers.append(x + w / 2.0)
                idxs.append(fi - start_f)
        fi += 1
    cap.release()
    if not frames:
        sys.exit("ERROR: no frames decoded in the requested range")

    tracked = len(centers) > 0
    if tracked:
        sm = smooth(centers)
        # clamp into valid crop range, then expand samples to every frame
        sm = [min(max(c, win_w / 2.0), W - win_w / 2.0) for c in sm]
        traj = []
        j = 0
        for n in range(len(frames)):
            while j + 1 < len(idxs) and idxs[j + 1] <= n:
                j += 1
            nxt = min(len(idxs) - 1, j + 1)
            # nearest-sample hold (step); trajectory already smoothed
            traj.append(sm[j] if abs(idxs[j] - n) <= abs(idxs[nxt] - n) else sm[nxt])
    else:
        traj = [W / 2.0] * len(frames)
    print(f"Frames: {len(frames)} | face samples: {len(centers)} | detector: {mode} | "
          f"mode: {'FACE-TRACKED' if tracked else 'CENTER FALLBACK (no faces detected)'}")

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp_video = out.with_suffix(".video_only.mp4")
    writer = cv2.VideoWriter(str(tmp_video), cv2.VideoWriter_fourcc(*"mp4v"), fps,
                             (args.width, args.height))
    for frame, cx in zip(frames, traj):
        x0 = int(min(max(cx - win_w / 2.0, 0), W - win_w))
        crop = frame[:, x0:x0 + win_w]
        writer.write(cv2.resize(crop, (args.width, args.height), interpolation=cv2.INTER_AREA))
    writer.release()

    exe = ffmpeg_exe()
    # mux trimmed source audio (seek on the second input) with rendered video
    cmd = [exe, "-hide_banner", "-y", "-i", str(tmp_video),
           "-ss", f"{args.start:.3f}", "-i", str(src)]
    if args.duration:
        cmd += ["-t", f"{args.duration:.3f}"]
    cmd += ["-map", "0:v:0", "-map", "1:a?", "-c:v", "libx264", "-preset", "medium",
            "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
            "-shortest", "-movflags", "+faststart", str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    tmp_video.unlink(missing_ok=True)
    if r.returncode != 0:
        sys.exit(f"ERROR muxing audio/encoding:\n{r.stderr[-1500:]}")
    print(f"Done -> {out}")


if __name__ == "__main__":
    main()
