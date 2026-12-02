import base64
import random
import secrets
import string
import sys
import uuid
from datetime import datetime
from urllib.request import pathname2url
from mw_common.mw_exception import MwException


class MwUtil:
    @staticmethod
    def uuid(is_upper=True) -> str:
        unique_id = str(uuid.uuid1())
        if is_upper:
            return unique_id.upper()
        return unique_id

    @staticmethod
    def uuid7(is_upper: bool = False, is_str: bool = False):
        unique_id = uuid.uuid7()
        if is_upper:
            return str(unique_id).upper()

        if is_str:
            return str(unique_id)

        return unique_id

    @staticmethod
    def get_random(length: int = 12) -> str:
        unique_id = MwUtil.uuid()
        unique_id = unique_id.replace("-", "")
        unique_id = unique_id[:length]
        return unique_id.lower()

    @staticmethod
    def get_random_6digit() -> str:
        random_number = random.randint(0, 999999)
        return "{:06d}".format(random_number)

    @staticmethod
    def get_random_code(length: int = 12) -> str:
        chars = "123456789ABCDEFGHJKMNPQRSTUVWXYZ"
        code = ''.join(secrets.choice(chars) for _ in range(length))
        return code

    @staticmethod
    def generate_alphanumeric_code(length: int = 4):
        code = ''.join(random.choices(f"{string.ascii_uppercase}{string.digits}", k=length))
        return code

    @staticmethod
    def get_random_string(length: int = 5) -> str:
        random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))
        return random_string

    @staticmethod
    def base64_encode(text, altchars=None):
        if not text:
            return None
        bytes_string = text.encode('utf-8')
        base64_bytes = base64.b64encode(bytes_string, altchars=altchars)
        base64_string = base64_bytes.decode('utf-8')
        return base64_string

    @staticmethod
    def base64_decode(base64_text, altchars=None):
        if not base64_text:
            return None
        bytes_string = base64_text.encode('utf-8')
        base64_bytes = base64.b64decode(bytes_string, altchars=altchars)
        base64_string = base64_bytes.decode('utf-8')
        return base64_string

    @staticmethod
    def import_from_string(import_name: str, silent: bool = False):
        if not import_name:
            return None
        import_name = import_name.replace(":", ".")
        try:
            try:
                __import__(import_name)
            except ImportError:
                if "." not in import_name:
                    raise
            else:
                return sys.modules[import_name]

            module_name, obj_name = import_name.rsplit(".", 1)
            module = __import__(module_name, globals(), locals(), [obj_name])
            try:
                if hasattr(module, obj_name):
                    return getattr(module, obj_name)
            except AttributeError as e:
                raise ImportError(e)

        except ImportError as e:
            if not silent:
                error = "Class path not found: " + import_name
                error += "\n" + str(e)
                raise MwException(error)

        return None

    @staticmethod
    def is_sub_class_of(child_class, parent_class, raise_exception=True, message="Not subclass") -> bool:
        if issubclass(child_class, parent_class):
            return True

        if raise_exception:
            raise MwException(message=message)
        return False

    @staticmethod
    def path2url(file_path):
        return pathname2url(file_path)

    @classmethod
    def fsp(cls):  # File Store Path
        now = datetime.now()
        return f"{now:%Y}/{now:%m}/{now:%d}/{uuid.uuid4().hex[:2]}"
