"""Scene containers used by project scenes.py files."""
import common as C
from core import FPS


class Sc:
    def __init__(self, name, kind, t0, t1, fn=None, rc=None):
        self.name, self.kind, self.t0, self.t1, self.fn, self.rc = name, kind, t0, t1, fn, rc
        self.f0, self.f1 = int(round(t0 * FPS)), int(round(t1 * FPS))


class Rec:
    """A scene made of screen-recording shots.
    shots:   [(g0, g1, raw_a, raw_b[, src_key])]  output time g0..g1 shows raw recording seconds raw_a..raw_b
             (speed = (raw_b-raw_a)/(g1-g0); <1 slow-mo, >1 fast-forward). Shots must be contiguous and cover t0..t1.
    overlay: fn(fr, T, rc) drawn over the recording (chips, rings, callouts). Use rc.m(T, x, y) to map recording
             pixel coords to canvas coords (handles zoom + vertical card layout).
    zoom:    optional fn(T) -> (z, fx, fy) in recording pixel coords.
    """

    def __init__(self, t0, t1, shots, overlay=None, fade_in=False, fade_out=False, zoom=None):
        self.t0, self.t1, self.shots, self.overlay = t0, t1, shots, overlay
        self.fade_in, self.fade_out, self.zoom = fade_in, fade_out, zoom
        self.views = {}       # src_key -> RecView (set by driver)

    def zoom_at(self, T):
        return self.zoom(T) if self.zoom else (1.0, None, None)

    def view_at(self, T):
        s = self.shot_for(T)
        return self.views[s[4] if len(s) > 4 else 'main']

    def m(self, T, x, y):
        z, fx, fy = self.zoom_at(T)
        return self.view_at(T).map(x, y, z, fx, fy)

    def shot_for(self, T):
        for s in self.shots:
            if s[0] - 1e-6 <= T < s[1] - 1e-6:
                return s
        return self.shots[-1]

    def raw_time(self, T):
        g0, g1, a, b = self.shot_for(T)[:4]
        return max(min(a + (T - g0) * (b - a) / (g1 - g0), max(a, b)), min(a, b))

    def raw_T(self, raw, shot_idx=0):
        """output time at which raw second `raw` is shown (use to place rings exactly when an action happens)."""
        g0, g1, a, b = self.shots[shot_idx][:4]
        return g0 + (raw - a) * (g1 - g0) / (b - a)


def G(name, i0, i1, fn):
    """graphic scene covering sentences i0..i1-1"""
    return Sc(name, 'g', C.BB[i0], C.BB[i1], fn=fn)


def Gt(name, t0, t1, fn):
    return Sc(name, 'g', t0, t1, fn=fn)


def R(name, i0, i1, shots, overlay=None, **kw):
    """recording scene covering sentences i0..i1-1"""
    rc = Rec(C.BB[i0], C.BB[i1], shots, overlay, **kw)
    return Sc(name, 'r', rc.t0, rc.t1, rc=rc)
