#!/bin/bash
# Quick check that the sandbox has what the video engine needs.
ok=1
for t in ffmpeg ffprobe python3; do command -v $t >/dev/null || { echo "MISSING: $t"; ok=0; }; done
python3 - <<'P' || ok=0
import importlib.util
bad=[m for m in ('numpy','cv2','PIL','scipy') if importlib.util.find_spec(m) is None]
print('python libs OK' if not bad else 'MISSING python libs: '+', '.join(bad))
raise SystemExit(1 if bad else 0)
P
echo "CPU cores: $(nproc)   (render speed ~ 2-3 s of compute per 1 s of video per core)"
ffmpeg -hide_banner -encoders 2>/dev/null | grep -q libx264 && echo "libx264 OK" || { echo "MISSING libx264"; ok=0; }
[ $ok = 1 ] && echo "ENV OK" || echo "ENV NOT OK - tell the user what is missing (no network => cannot pip install)"
