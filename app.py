# ============================================================
#   OBFUSCATED BY ShihabXOFC
#   Telegram Channel : https://t.me/ShihabXOFC
#   Engine : v8.0 Ultra Safe (F-String + Logo + ANSI)
#   Timestamp : 2026-12-18 10:31:20
# ============================================================
import base64 as _ShihabXOFC_b64
_ShihabXOFC_SIGN = "ShihabXOFC"
_ShihabXOFC_CHANNEL = "https://t.me/ShihabXOFC"
_ShihabXOFC_HASH = "1e9a195c4fa6"

import json  # ShihabXOFC
from flask import Flask, Response, request  # ShihabXOFC
# ShihabXOFC :: Protected Block
from flask_cors import CORS  # ShihabXOFC
from iad_proto import VercelFFInfoService  # ShihabXOFC

app = Flask(__name__)  # ShihabXOFC
# ShihabXOFC :: Protected Block
CORS(app)  # ShihabXOFC
app.json.sort_keys = False  # ShihabXOFC

info_service = VercelFFInfoService()  # ShihabXOFC


# ShihabXOFC :: Protected Block
def make_json_response(data: dict, status_code: int = 200) -> Response:  # ShihabXOFC
    body = json.dumps(data, indent=2, ensure_ascii=False)  # ShihabXOFC
    return Response(body, status=status_code, mimetype=_ShihabXOFC_b64.b64decode('YXBwbGljYXRpb24vanNvbjsgY2hhcnNldD11dGYtOA==').decode('utf-8'))  # ShihabXOFC


# ShihabXOFC :: Protected Block
@app.route(_ShihabXOFC_b64.b64decode('Lw==').decode('utf-8'), methods=[_ShihabXOFC_b64.b64decode('R0VU').decode('utf-8')])  # ShihabXOFC
def root():  # ShihabXOFC
    return make_json_response({  # ShihabXOFC
        # ShihabXOFC :: Protected Block
        _ShihabXOFC_b64.b64decode('c2VydmljZQ==').decode('utf-8'): _ShihabXOFC_b64.b64decode('RnJlZSBGaXJlIE9CNTYgUGxheWVyIEluZm8gQVBJIChWZXJjZWwgUmVhZHkp').decode('utf-8'),  # ShihabXOFC
        _ShihabXOFC_b64.b64decode('ZGV2ZWxvcGVy').decode('utf-8'): _ShihabXOFC_b64.b64decode('U2hpaGFiIHZhaQ==').decode('utf-8'),  # ShihabXOFC
        _ShihabXOFC_b64.b64decode('dGVsZWdyYW0=').decode('utf-8'): _ShihabXOFC_b64.b64decode('aHR0cHM6Ly90Lm1lL1NoaWhhYlhPRkM=').decode('utf-8'),  # ShihabXOFC
        # ShihabXOFC :: Protected Block
        _ShihabXOFC_b64.b64decode('c3RhdHVz').decode('utf-8'): _ShihabXOFC_b64.b64decode('b25saW5l').decode('utf-8'),  # ShihabXOFC
        _ShihabXOFC_b64.b64decode('ZW5kcG9pbnQ=').decode('utf-8'): _ShihabXOFC_b64.b64decode('L2luZm8/dWlkPXtmZl91aWR9').decode('utf-8')  # ShihabXOFC
    })  # ShihabXOFC


# ShihabXOFC :: Protected Block
@app.route(_ShihabXOFC_b64.b64decode('L2luZm8=').decode('utf-8'), methods=[_ShihabXOFC_b64.b64decode('R0VU').decode('utf-8'), _ShihabXOFC_b64.b64decode('UE9TVA==').decode('utf-8')])  # ShihabXOFC
def get_player_info():  # ShihabXOFC
    if request.method == _ShihabXOFC_b64.b64decode('UE9TVA==').decode('utf-8') and request.is_json:  # ShihabXOFC
        # ShihabXOFC :: Protected Block
        payload = request.get_json(silent=True) or {}  # ShihabXOFC
        uid_str = str(payload.get(_ShihabXOFC_b64.b64decode('dWlk').decode('utf-8'), "")).strip()  # ShihabXOFC
    else:  # ShihabXOFC
        # ShihabXOFC :: Protected Block
        uid_str = str(request.args.get(_ShihabXOFC_b64.b64decode('dWlk').decode('utf-8'), "")).strip()  # ShihabXOFC

    if not uid_str or not uid_str.isdigit():  # ShihabXOFC
        return make_json_response({  # ShihabXOFC
            # ShihabXOFC :: Protected Block
            _ShihabXOFC_b64.b64decode('c3RhdHVz').decode('utf-8'): _ShihabXOFC_b64.b64decode('ZXJyb3I=').decode('utf-8'),  # ShihabXOFC
            _ShihabXOFC_b64.b64decode('ZGV2ZWxvcGVy').decode('utf-8'): _ShihabXOFC_b64.b64decode('U2hpaGFiIHZhaQ==').decode('utf-8'),  # ShihabXOFC
            _ShihabXOFC_b64.b64decode('bWVzc2FnZQ==').decode('utf-8'): _ShihabXOFC_b64.b64decode('VmFsaWQgbnVtZXJpY2FsIEZyZWUgRmlyZSBVSUQgaXMgcmVxdWlyZWQgKD91aWQ9MTcwNDE0MDA1MCk=').decode('utf-8')  # ShihabXOFC
        # ShihabXOFC :: Protected Block
        }, 400)  # ShihabXOFC

    try:  # ShihabXOFC
        data = info_service.lookup_player(int(uid_str))  # ShihabXOFC
        # ShihabXOFC :: Protected Block
        return make_json_response(data, 200)  # ShihabXOFC
    except ValueError as val_err:  # ShihabXOFC
        return make_json_response({  # ShihabXOFC
            # ShihabXOFC :: Protected Block
            _ShihabXOFC_b64.b64decode('c3RhdHVz').decode('utf-8'): _ShihabXOFC_b64.b64decode('ZXJyb3I=').decode('utf-8'),  # ShihabXOFC
            _ShihabXOFC_b64.b64decode('ZGV2ZWxvcGVy').decode('utf-8'): _ShihabXOFC_b64.b64decode('U2hpaGFiIHZhaQ==').decode('utf-8'),  # ShihabXOFC
            _ShihabXOFC_b64.b64decode('bWVzc2FnZQ==').decode('utf-8'): str(val_err)  # ShihabXOFC
        # ShihabXOFC :: Protected Block
        }, 404)  # ShihabXOFC
    except Exception as err:  # ShihabXOFC
        return make_json_response({  # ShihabXOFC
            # ShihabXOFC :: Protected Block
            _ShihabXOFC_b64.b64decode('c3RhdHVz').decode('utf-8'): _ShihabXOFC_b64.b64decode('ZXJyb3I=').decode('utf-8'),  # ShihabXOFC
            _ShihabXOFC_b64.b64decode('ZGV2ZWxvcGVy').decode('utf-8'): _ShihabXOFC_b64.b64decode('U2hpaGFiIHZhaQ==').decode('utf-8'),  # ShihabXOFC
            _ShihabXOFC_b64.b64decode('bWVzc2FnZQ==').decode('utf-8'): str(err)  # ShihabXOFC
        # ShihabXOFC :: Protected Block
        }, 500)  # ShihabXOFC


if __name__ == _ShihabXOFC_b64.b64decode('X19tYWluX18=').decode('utf-8'):  # ShihabXOFC
    app.run(host=_ShihabXOFC_b64.b64decode('MC4wLjAuMA==').decode('utf-8'), port=5003, debug=False)  # ShihabXOFC

# === End of ShihabXOFC Protected Code ===
# Telegram Channel : https://t.me/ShihabXOFC
_ShihabXOFC_VERIFY = lambda: "ShihabXOFC OK"
_ShihabXOFC_PROTECTED = True
