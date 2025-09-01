import base64
from django.http import JsonResponse
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from auth.repositories.madrasha_repository import MadrashaRepository

class MadrashaService:

    @staticmethod
    def decrypt_value(value: str, iv: str, key: bytes) -> str:
        try:
            aesgcm = AESGCM(key)
            return aesgcm.decrypt(
                base64.b64decode(iv),
                base64.b64decode(value),
                None
            ).decode()
        except Exception as e:
            print(f"Decryption error: {e}")
            return None

    @staticmethod
    def check_madrasha(elhaqno: str, mobile: str):
        # Step 1: Check elhaqno
        elhaq = MadrashaRepository.get_by_elhaqno(elhaqno)
        if not elhaq:
            return JsonResponse({"elhaqno": "ইলহাক নম্বর সঠিক নয়।"}, status=400)

        # Step 2: Check mobile
        mob = MadrashaRepository.get_by_mobile(mobile)
        if not mob:
            return JsonResponse({"mobile": "মোবাইল নম্বর সঠিক নয়।"}, status=400)

        # Step 3: Check both match
        madrasha = MadrashaRepository.check_match(elhaqno, mobile)
        if not madrasha:
            return JsonResponse({
                "elhaqno": "ইলহাক নম্বর ও মোবাইল নম্বর একসাথে মিলে নাই।",
                "mobile": "ইলহাক নম্বর ও মোবাইল নম্বর একসাথে মিলে নাই।"
            }, status=400)

        # Compose response dict for frontend
        custom_code = f"AW{getattr(madrasha, 'id', '')}"
        return {
            'madrasha_name': getattr(madrasha, 'mname', None),
            'thana': getattr(madrasha, 'vill', None),
            'post': getattr(madrasha, 'post', None),
            'registration_code': custom_code,
            'custom_code': custom_code,
            'markaz_serial': getattr(madrasha, 'markaz_serial', None),
            'stage': getattr(madrasha, 'stage', None),
            'mtype': getattr(madrasha, 'mtype', None)
        }