# 4OP

Stock comma.ai openpilot with a small display-only customization set.

Base: commaai/openpilot master, `8acf04083f23506c550aec6d19a8725c7c90a737` (1.0.1).

- Path: yellow for predicted acceleration within ±0.15 m/s²; progressively
  stronger green/red up to ±2 m/s². Uses the stock predicted path acceleration,
  not measured pedal pressure. Retains stock path opacity and the stock green
  path when openpilot does not control longitudinal motion.
- Onroad border (comma 3X) and confidence status colors (comma four): BluePilot
  blue when disengaged, gray during override, green when engaged. Confidence
  warning colors and stock alerts keep their original behavior and priority.
- Bottom-right lead panel: BluePilot radar/camera icons and source-colored
  outline, lead distance, lead speed, and time headway. Uses existing stock
  radarState data; a camera label means the lead is not radar-matched. Supports
  meters/km/h and feet/mph. Hides for absent leads, invalid/stale messages, and
  invalid measurements. Moves up for right-hand-drive driver monitoring and
  leaves the comma four confidence marker's right-edge strip clear.

BluePilot reference: FastGTP05/openpilot branch `2`, commit
`259b03af6fe1d3179155126ab17dc5bdd419c28f`. Icons retain the source MIT license
in `openpilot/selfdrive/assets/4op/LICENSE`.

No lateral controller, longitudinal controller, model, vehicle tuning, safety
limits, or submodule changes. BluePilot coasting is not included: branch `1`'s
`LongitudinalExt` also changes brake/precharge thresholds, limits the downward
acceleration rate, and overrides acceleration with no lead. It requires a
separate Ford longitudinal port and closed-loop validation, rather than a UI
change. Stock openpilot's own coasting remains available as upstream implements it.

Validation: Linux x86-64 `scons --minimal` build, display calculation unit tests,
lint, native graphics rendering of radar/camera/absent/stale/right-hand-drive
cases, and comma four main layout initialization. Physical ARM64 device and
onroad validation remain outstanding. This
source repository is not a prebuilt device release. See [installation
instructions](INSTALL_4OP.md) for the comma four development installer.
