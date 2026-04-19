from __future__ import annotations

from flask import Blueprint, jsonify, request

from ...extensions import db
from ...models import Bin
from ...utils.bin_logic import update_bin_fill_level

bp = Blueprint("api", __name__, url_prefix="/api")


@bp.post("/sensor/update")
def sensor_update():
    """
    Simulated IoT endpoint.
    Example payload:
      {"bin_code":"BIN-001","fill_level":82}
    """

    data = request.get_json(silent=True) or {}
    bin_code = (data.get("bin_code") or "").strip().upper()
    fill_level = data.get("fill_level")
    if not bin_code or fill_level is None:
        return jsonify({"ok": False, "error": "bin_code and fill_level are required"}), 400

    b = Bin.query.filter_by(bin_code=bin_code).first()
    if not b:
        return jsonify({"ok": False, "error": "bin not found"}), 404

    update_bin_fill_level(b, int(fill_level), source="api")
    db.session.commit()
    return jsonify({"ok": True, "bin_code": b.bin_code, "fill_level": b.fill_level, "status": b.status})

