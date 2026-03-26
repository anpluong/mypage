# import json
# import random
# import string
# from django.http import JsonResponse
# from django.views.decorators.csrf import csrf_exempt
# from .models import StateFormat

# @csrf_exempt
# def generate_xid_api(request):
#     if request.method != "POST":
#         return JsonResponse({"error": "Only POST is allowed"}, status=405)

#     try:
#         body = json.loads(request.body)
#         state_code = body.get("state_code", "").strip().upper()

#         record = StateFormat.objects.get(state_code=state_code)

#         random_part = "".join(random.choices(string.digits, k=8))
#         generated_xid = record.xid_format.replace("XXXXXXXX", random_part)

#         return JsonResponse({"generated_xid": generated_xid})

#     except StateFormat.DoesNotExist:
#         return JsonResponse(
#             {"error": f"No format found for state code '{state_code}'"},
#             status=404
#         )

import json
import random
import string
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt


def random_part(length):
    chars = string.ascii_uppercase + string.digits  # ✅ only uppercase
    return ''.join(random.choices(chars, k=length))


def generate_xid():
    return (
        f"{random_part(8)}-"
        f"{random_part(4)}-"
        f"{random_part(4)}-"
        f"{random_part(4)}-"
        f"{random_part(12)}"
    )


@csrf_exempt
def generate_xid_api(request):
    if request.method != "POST":
        return JsonResponse({"error": "Only POST is allowed"}, status=405)

    try:
        body = json.loads(request.body)
        state_code = body.get("state_code", "").strip().upper()

        if not state_code:
            return JsonResponse({"error": "state_code is required"}, status=400)

        return JsonResponse({
            "state_code": state_code,
            "generated_xid": generate_xid()
        })

    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON body"}, status=400)