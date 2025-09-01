from ..model.madrashas import madrashas

class MadrashaRepository:
    @staticmethod
    def get_by_elhaqno(elhaqno: str):
        try:
            return madrashas.objects.get(elhaqno=elhaqno)
        except madrashas.DoesNotExist:
            return None

    @staticmethod
    def get_by_mobile(mobile: str):
        try:
            return madrashas.objects.get(mobile=mobile)
        except madrashas.DoesNotExist:
            return None

    @staticmethod
    def check_match(elhaqno: str, mobile: str):
        try:
            return madrashas.objects.get(elhaqno=elhaqno, mobile=mobile)
        except madrashas.DoesNotExist:
            return None
