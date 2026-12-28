// Original helper: deterministic sampling of drawn cels, independent of render clock.
export function celFrame(frame, fps, animationFps = 24) {
  if (!Number.isInteger(frame) || frame < 0 || !Number.isFinite(fps) || fps <= 0 ||
      !Number.isFinite(animationFps) || animationFps <= 0) throw new RangeError("invalid frame or fps");
  return Math.floor(frame * animationFps / fps);
}

export function holdFrame(frame, fps, hold = 2, animationFps = 24) {
  if (!Number.isInteger(hold) || hold < 1) throw new RangeError("invalid hold");
  return Math.floor(celFrame(frame, fps, animationFps) / hold) * hold;
}

export function celAt(frame, fps, keys, animationFps = 24) {
  if (!Array.isArray(keys) || keys.length === 0 || keys[0].from !== 0 ||
      keys.some((k, i) => !Number.isInteger(k.from) || typeof k.asset !== "string" ||
        !k.asset || (i > 0 && k.from <= keys[i - 1].from))) throw new RangeError("invalid exposure track");
  const t = celFrame(frame, fps, animationFps);
  let lo = 0, hi = keys.length;
  while (hi - lo > 1) {
    const mid = (lo + hi) >> 1;
    if (keys[mid].from <= t) lo = mid;
    else hi = mid;
  }
  return keys[lo].asset;
}
