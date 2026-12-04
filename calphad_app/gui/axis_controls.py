"""Reusable axis-limit control widget for any LazyCanvas plot.

Provides X/Y min/max spinboxes, auto-fit and reset buttons, and
optional scroll-wheel zoom on the canvas itself.
"""

from __future__ import annotations

from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import (
    QDoubleSpinBox, QHBoxLayout, QLabel, QPushButton, QWidget,
)


class AxisControls(QWidget):
    """Compact axis-limit controls that bind to a LazyCanvas.

    Usage::

        self.canvas = LazyCanvas(figsize=(8, 5), dpi=100)
        self.axis_ctrl = AxisControls(self.canvas)
        layout.addWidget(self.axis_ctrl)
        layout.addWidget(self.canvas, stretch=1)

        # After plotting:
        self.axis_ctrl.capture_limits()   # store current as defaults
    """

    limits_changed = pyqtSignal()  # emitted whenever user adjusts limits

    def __init__(self, canvas, parent=None):
        super().__init__(parent)
        self._canvas = canvas
        self._defaults: dict | None = None  # {xmin, xmax, ymin, ymax}
        self._building = False  # guard against feedback loops

        self._build_ui()
        self._connect_scroll_zoom()

    # ------------------------------------------------------------------
    # UI
    # ------------------------------------------------------------------

    def _build_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(4)

        style = (
            "QDoubleSpinBox { background: #2a2a3c; color: #E0E0E0; "
            "border: 1px solid #444466; border-radius: 3px; padding: 1px 4px; "
            "font-size: 11px; min-width: 70px; }"
            "QDoubleSpinBox:focus { border-color: #4FC3F7; }"
            "QLabel { color: #90CAF9; font-size: 11px; }"
        )
        self.setStyleSheet(style)

        # X axis
        layout.addWidget(QLabel("X:"))
        self.x_min = self._make_spin(-1e12, 1e12, 6)
        layout.addWidget(self.x_min)
        layout.addWidget(QLabel("–"))
        self.x_max = self._make_spin(-1e12, 1e12, 6)
        layout.addWidget(self.x_max)

        layout.addSpacing(8)

        # Y axis
        layout.addWidget(QLabel("Y:"))
        self.y_min = self._make_spin(-1e12, 1e12, 6)
        layout.addWidget(self.y_min)
        layout.addWidget(QLabel("–"))
        self.y_max = self._make_spin(-1e12, 1e12, 6)
        layout.addWidget(self.y_max)

        layout.addSpacing(8)

        # Apply button
        self.apply_btn = QPushButton("Apply")
        self.apply_btn.setToolTip("Apply the axis limits to the plot")
        self.apply_btn.setStyleSheet(
            "QPushButton { background: #3d5afe; color: white; border: none; "
            "border-radius: 3px; padding: 3px 10px; font-size: 11px; }"
            "QPushButton:hover { background: #536dfe; }"
        )
        self.apply_btn.clicked.connect(self._apply_limits)
        layout.addWidget(self.apply_btn)

        # Auto-fit button
        self.auto_btn = QPushButton("Auto")
        self.auto_btn.setToolTip("Reset axes to the original auto-fit limits")
        self.auto_btn.setStyleSheet(
            "QPushButton { background: #455a64; color: white; border: none; "
            "border-radius: 3px; padding: 3px 10px; font-size: 11px; }"
            "QPushButton:hover { background: #546e7a; }"
        )
        self.auto_btn.clicked.connect(self._reset_to_auto)
        layout.addWidget(self.auto_btn)

        layout.addStretch()

    def _make_spin(self, lo: float, hi: float, decimals: int) -> QDoubleSpinBox:
        spin = QDoubleSpinBox()
        spin.setRange(lo, hi)
        spin.setDecimals(decimals)
        spin.setSingleStep(0)  # no arrow step — user types values
        spin.setKeyboardTracking(False)
        return spin

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def capture_limits(self):
        """Read current axis limits from the canvas and store as defaults.

        Call this right after plotting + canvas.draw().
        """
        lims = self._read_canvas_limits()
        if lims is None:
            return
        self._defaults = lims
        self._populate_spins(lims)

    def _read_canvas_limits(self) -> dict | None:
        if not self._canvas.is_materialized:
            return None
        axes = self._canvas.figure.get_axes()
        if not axes:
            return None
        ax = axes[0]
        xmin, xmax = ax.get_xlim()
        ymin, ymax = ax.get_ylim()
        return {"xmin": xmin, "xmax": xmax, "ymin": ymin, "ymax": ymax}

    def _populate_spins(self, lims: dict):
        self._building = True
        self.x_min.setValue(lims["xmin"])
        self.x_max.setValue(lims["xmax"])
        self.y_min.setValue(lims["ymin"])
        self.y_max.setValue(lims["ymax"])
        self._building = False

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def _apply_limits(self):
        if not self._canvas.is_materialized:
            return
        axes = self._canvas.figure.get_axes()
        if not axes:
            return
        ax = axes[0]

        xmin = self.x_min.value()
        xmax = self.x_max.value()
        ymin = self.y_min.value()
        ymax = self.y_max.value()

        if xmin >= xmax or ymin >= ymax:
            return  # invalid range

        ax.set_xlim(xmin, xmax)
        ax.set_ylim(ymin, ymax)

        # Sync secondary axes if present (temperature unit conversions etc.)
        for sec_ax in axes[1:]:
            try:
                # Secondary axes created via secondary_xaxis / secondary_yaxis
                # automatically update when the primary is redrawn
                pass
            except Exception:
                pass

        self._canvas.draw_idle()
        self.limits_changed.emit()

    def _reset_to_auto(self):
        if self._defaults is None:
            return
        self._populate_spins(self._defaults)
        self._apply_limits()

    # ------------------------------------------------------------------
    # Scroll-wheel zoom on the canvas
    # ------------------------------------------------------------------

    def _connect_scroll_zoom(self):
        """Connect mouse scroll on the canvas for interactive zoom."""
        self._canvas.mpl_connect("scroll_event", self._on_scroll)

    def _on_scroll(self, event):
        """Zoom in/out centered on cursor position."""
        if event.inaxes is None:
            return
        ax = event.inaxes
        # Only act on the primary axes (index 0)
        all_axes = self._canvas.figure.get_axes()
        if all_axes and ax is not all_axes[0]:
            # Allow zoom on primary axes only to avoid confusion
            ax = all_axes[0]
            if event.inaxes is not ax:
                return

        factor = 0.8 if event.button == "up" else 1.25

        xmin, xmax = ax.get_xlim()
        ymin, ymax = ax.get_ylim()

        # Zoom centered on cursor
        xdata = event.xdata if event.xdata is not None else (xmin + xmax) / 2
        ydata = event.ydata if event.ydata is not None else (ymin + ymax) / 2

        new_xmin = xdata - (xdata - xmin) * factor
        new_xmax = xdata + (xmax - xdata) * factor
        new_ymin = ydata - (ydata - ymin) * factor
        new_ymax = ydata + (ymax - ydata) * factor

        ax.set_xlim(new_xmin, new_xmax)
        ax.set_ylim(new_ymin, new_ymax)

        # Update spinboxes to reflect new limits
        self._building = True
        self.x_min.setValue(new_xmin)
        self.x_max.setValue(new_xmax)
        self.y_min.setValue(new_ymin)
        self.y_max.setValue(new_ymax)
        self._building = False

        self._canvas.draw_idle()
        self.limits_changed.emit()
