"""Compact BluePilot-style lead metrics using stock radarState data."""
import raylib_nb as rl
from openpilot.selfdrive.ui.onroad.custom_display import lead_labels
from openpilot.selfdrive.ui.ui_state import ui_state
from openpilot.system.ui.lib.application import gui_app, FontWeight
from openpilot.system.ui.widgets import Widget


class LeadIndicator(Widget):
  def __init__(self):
    super().__init__()
    self._font = gui_app.font(FontWeight.SEMI_BOLD)
    self._radar = gui_app.texture("4op/img_radar.png", 64, 64)
    self._camera = gui_app.texture("4op/img_vision.png", 64, 64)

  def _render(self, rect: rl.Rectangle):
    sm = ui_state.sm
    # Do not leave a stale distance on screen when the data stream stops.
    if not ui_state.started or not sm.all_checks(['radarState', 'carState']):
      return
    lead = sm['radarState'].leadOne
    labels = lead_labels(lead.dRel, lead.vRel, sm['carState'].vEgo, ui_state.is_metric) if lead.present else None
    if labels is None:
      return

    scale = min(1.0, rect.width / 1100, rect.height / 700)
    width, height, margin = 350 * scale, 172 * scale, 36 * scale
    # comma four's confidence marker travels along the right edge.
    right_margin = 50 if rect.height < 500 else margin
    x = rect.x + rect.width - width - right_margin
    # Driver monitoring occupies the bottom-right on right-hand-drive cars.
    rhd = sm.valid['driverMonitoringState'] and sm['driverMonitoringState'].isRHD
    y = rect.y + rect.height - height - margin - (200 * scale if rhd else 0)
    panel = rl.Rectangle(x, y, width, height)
    border = rl.Color(0, 100, 200, 255) if lead.radar else rl.Color(201, 34, 49, 255)
    rl.draw_rectangle_rounded(panel, 0.2, 10, rl.Color(32, 33, 35, 220))
    rl.draw_rectangle_rounded_lines_ex(panel, 0.2, 10, 3 * scale, border)
    icon = self._radar if lead.radar else self._camera
    rl.draw_texture_pro(icon, rl.Rectangle(0, 0, icon.width, icon.height),
                        rl.Rectangle(x + 12 * scale, y + 12 * scale, 52 * scale, 52 * scale),
                        rl.Vector2(0, 0), 0, rl.WHITE)
    rl.draw_text_ex(self._font, "RADAR" if lead.radar else "CAMERA", rl.Vector2(x + 78 * scale, y + 18 * scale), 30 * scale, 0, rl.WHITE)
    rl.draw_text_ex(self._font, labels[0], rl.Vector2(x + 18 * scale, y + 66 * scale), 48 * scale, 0, rl.WHITE)
    rl.draw_text_ex(self._font, f"{labels[1]}  |  {labels[2]}", rl.Vector2(x + 18 * scale, y + 128 * scale), 24 * scale, 0, rl.WHITE)
