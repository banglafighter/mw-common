import calendar
import time as time_module
from datetime import datetime, date, timedelta, time
from .mw_common_data import DateData
from .mw_exception import MwException
from .nested.iso_date_time import ISO8601Time


class DateUtil:

    @classmethod
    def format_time(cls, time_data: time, date_format: str = "%H:%M:%S"):
        if time_data is None:
            raise MwException("time_data cannot be None")
        return time_data.strftime(date_format)

    @classmethod
    def format_date(cls, date_data, date_format: str = "%d/%m/%Y"):
        return date_data.strftime(date_format)

    @classmethod
    def format_datetime(cls, datetime_data: datetime, datetime_format: str = "%d/%m/%Y %H:%M:%S") -> str:
        if datetime_data is None:
            raise MwException("datetime_data cannot be None")
        return datetime_data.strftime(datetime_format)

    @classmethod
    def string_to_datetime(cls, string_date: str, date_format: str = "%d/%m/%Y %H:%M:%S"):
        date_time_data = datetime.strptime(string_date, date_format)
        if date_time_data:
            return date_time_data
        return None

    @classmethod
    def iso_string_to_datetime(cls, string_date: str):
        date_time_data = datetime.fromisoformat(string_date)
        if date_time_data:
            return date_time_data
        return None

    @classmethod
    def string_to_date(cls, string_date: str, date_format: str = "%d/%m/%Y"):
        date_time_data = cls.string_to_datetime(string_date, date_format)
        if date_time_data:
            return date_time_data.date()
        return None

    @classmethod
    def format_today(cls, date_format: str = "%d/%m/%Y"):
        today = datetime.today()
        return today.strftime(date_format)

    @classmethod
    def start_of_day(cls, string_date: str | date | datetime = None, date_format: str = "%d/%m/%Y", send_string: bool = False):
        if not string_date:
            string_date = cls.format_today(date_format=date_format)

        if isinstance(string_date, date):
            string_date = cls.format_date(string_date, date_format=date_format)

        if isinstance(string_date, datetime):
            string_date = cls.format_datetime(string_date, datetime_format=date_format)

        starting_datetime = f"{string_date} 00:00:00"

        if send_string:
            return starting_datetime

        return cls.string_to_datetime(string_date=starting_datetime, date_format=f"{date_format} %H:%M:%S")

    @classmethod
    def end_of_day(cls, string_date: str | date | datetime = None, date_format: str = "%d/%m/%Y", send_string: bool = False):
        if not string_date:
            string_date = cls.format_today(date_format=date_format)

        if isinstance(string_date, date):
            string_date = cls.format_date(string_date, date_format=date_format)

        if isinstance(string_date, datetime):
            string_date = cls.format_datetime(string_date, datetime_format=date_format)

        starting_datetime = f"{string_date} 23:59:59"

        if send_string:
            return starting_datetime
        return cls.string_to_datetime(string_date=starting_datetime, date_format=f"{date_format} %H:%M:%S")

    @classmethod
    def start_of_month(cls, date_object: date = None) -> date:
        if not date_object:
            date_object = date.today()
        return date(date_object.year, date_object.month, 1)

    @classmethod
    def end_of_month(cls, date_object: date = None) -> date:
        if not date_object:
            date_object = date.today()
        last_day = calendar.monthrange(date_object.year, date_object.month)[1]
        return date(date_object.year, date_object.month, last_day)

    @classmethod
    def get_days_between(cls, start_date: date | datetime, end_date: date | datetime) -> list[date]:
        if isinstance(start_date, datetime):
            start_date = start_date.date()

        if isinstance(end_date, datetime):
            end_date = end_date.date()

        if start_date > end_date:
            return []

        return [
            start_date + timedelta(days=i)
            for i in range((end_date - start_date).days + 1)
        ]

    @classmethod
    def get_weekday(cls):
        today = date.today()
        return today.strftime("%A")

    @classmethod
    def get_db_datetime(cls):
        return datetime.now()

    @classmethod
    def get_db_date(cls) -> date:
        return date.today()

    @classmethod
    def get_timestamp(cls):
        return int(time_module.time() * 1000)

    @classmethod
    def create_date(cls, day: int, month: int, year: int) -> date:
        return date(year, month, day)

    @classmethod
    def get_date_components(cls, input_date: date = None) -> DateData:
        if not input_date:
            input_date = date.today()
        date_data = DateData(
            year=input_date.year,
            month=input_date.month,
            yearShort=int(input_date.strftime("%y")),
            monthName=input_date.strftime("%B"),
            monthShort=input_date.strftime("%b"),
            day=input_date.day,
            weekday=input_date.strftime("%A"),
            dayOfYear=input_date.strftime("%j"),
            weekOfYear=input_date.strftime("%W")
        )
        return date_data

    @classmethod
    def get_days(cls, to_date: date | datetime, from_date: date | datetime | None = None):
        if to_date is None:
            raise MwException("to_date cannot be None")

        if isinstance(to_date, datetime):
            to_date = to_date.date()
        if from_date is None:
            from_date = date.today()
        elif isinstance(from_date, datetime):
            from_date = from_date.date()
        return (from_date - to_date).days

    @classmethod
    def add_days(cls, base_date: date | datetime, days: int) -> date | datetime:
        if base_date is None:
            raise MwException("base_date cannot be None")
        return base_date + timedelta(days=days)

    @classmethod
    def add_time(cls, base_date: date | datetime, hours: int = 0, minutes: int = 0, seconds: int = 0) -> date | datetime:
        if base_date is None:
            raise MwException("base_date cannot be None")
        return base_date + timedelta(hours=hours, minutes=minutes, seconds=seconds)

    @classmethod
    def subtract_time(cls, base_date: date | datetime, hours: int = 0, minutes: int = 0, seconds: int = 0) -> date | datetime:
        if base_date is None:
            raise MwException("base_date cannot be None")
        return base_date - timedelta(hours=hours, minutes=minutes, seconds=seconds)

    @classmethod
    def subtract_days(cls, base_date: date | datetime, days: int) -> date | datetime:
        return cls.add_days(base_date, -days)

    @classmethod
    def today(cls) -> date:
        return date.today()

    @classmethod
    def today_datetime(cls) -> datetime:
        return datetime.now()

    @classmethod
    def current_year(cls, value: date | datetime | None = None) -> int:
        if value is None:
            value = datetime.now()
        return value.year

    @classmethod
    def current_month(cls, value: date | datetime | None = None) -> int:
        if value is None:
            value = datetime.now()
        return value.month

    @classmethod
    def current_day(cls, value: date | datetime | None = None) -> int:
        if value is None:
            value = datetime.now()
        return value.day

    @classmethod
    def current_year_name(cls, value: date | datetime | None = None) -> str:
        return (value if value is not None else datetime.now()).strftime("%Y")

    @classmethod
    def current_month_name(cls, value: date | datetime | None = None, short: bool = False) -> str:
        return (value if value is not None else datetime.now()).strftime("%b" if short else "%B")

    @classmethod
    def current_day_name(cls, value: date | datetime | None = None, short: bool = False) -> str:
        return (value if value is not None else datetime.now()).strftime("%a" if short else "%A")

    @classmethod
    def current_time(cls):
        return datetime.now().time()

    @classmethod
    def start_date_time_of_year(cls, year: int = None) -> datetime:
        if not year:
            year = cls.current_year()
        return datetime(year, 1, 1)

    @classmethod
    def end_date_time_of_year(cls, year: int = None) -> datetime:
        if not year:
            year = cls.current_year()
        return datetime(year, 12, 31, 23, 59, 59)

    @classmethod
    def iso_8601(cls, duration: str) -> ISO8601Time:
        return ISO8601Time(duration=duration)

    @classmethod
    def get_duration(cls, previous: datetime, current: datetime = None, *, formatted: bool = True, show_minutes: bool = True, show_seconds: bool = True, day: str = None, hour: str = None, minute: str = None, second: str = None) -> str | dict:
        DEFAULT_LABELS = {
            "day": ("day", "days"),
            "hour": ("hour", "hours"),
            "minute": ("minute", "minutes"),
            "second": ("second", "seconds"),
        }

        if previous is None:
            raise MwException("previous datetime is required")

        if current is None:
            current = datetime.now(tz=previous.tzinfo)

        if current < previous:
            raise MwException("current must be after previous")

        delta = current - previous
        total_seconds = int(delta.total_seconds())

        days = total_seconds // 86400
        remainder = total_seconds % 86400

        hours = remainder // 3600
        remainder %= 3600

        minutes = remainder // 60
        seconds = remainder % 60

        data = {
            "days": days,
            "hours": hours,
            "minutes": minutes,
            "seconds": seconds,
            "total_minutes": total_seconds // 60,
            "total_seconds": total_seconds,
        }

        if not formatted:
            return data

        def label(value: int, unit: str, override: str) -> str:
            if override:
                return f"{value}{override}"
            singular, plural = DEFAULT_LABELS[unit]
            name = singular if value == 1 else plural
            return f"{value} {name}"

        parts = []

        if days:
            parts.append(label(days, "day", day))
        if hours:
            parts.append(label(hours, "hour", hour))
        if show_minutes and minutes:
            parts.append(label(minutes, "minute", minute))
        if show_seconds and seconds:
            parts.append(label(seconds, "second", second))

        return " ".join(parts) if parts else ""

    @classmethod
    def get_day_of_week(cls, base_date: date | datetime) -> str:
        return base_date.strftime("%A")


# Python datetime format codes:
#
# Date:
# %d = Day of month, zero-padded (01-31)
# %e = Day of month, space-padded (platform dependent)
# %j = Day of year (001-366)
# %a = Abbreviated weekday name (Mon, Tue, Wed)
# %A = Full weekday name (Monday, Tuesday)
# %w = Weekday number (0=Sunday, 6=Saturday)
# %u = ISO weekday number (1=Monday, 7=Sunday)
#
# %m = Month number, zero-padded (01-12)
# %b = Abbreviated month name (Jan, Feb, Mar)
# %B = Full month name (January, February)
#
# %y = Year without century (00-99)
# %Y = Year with century (e.g. 2026)
#
# Week:
# %U = Week number, Sunday as first day (00-53)
# %W = Week number, Monday as first day (00-53)
# %V = ISO week number (01-53)
# %G = ISO year
#
# Time:
# %H = Hour, 24-hour format (00-23)
# %I = Hour, 12-hour format (01-12)
# %M = Minute (00-59)
# %S = Second (00-59)
# %f = Microsecond (000000-999999)
# %p = AM / PM
#
# Timezone:
# %z = UTC offset (e.g. +0600)
# %Z = Timezone name
#
# Combined:
# %c = Locale date and time representation
# %x = Locale date representation
# %X = Locale time representation
#
# Literal:
# %% = Percent sign (%)
#
# Common formats:
#
# "%d/%m/%Y"
# 07/10/2026
#
# "%d-%m-%Y"
# 07-10-2026
#
# "%Y-%m-%d"
# 2026-10-07
#
# "%d %B %Y"
# 07 October 2026
#
# "%d %b %Y"
# 07 Oct 2026
#
# "%A, %d %B %Y"
# Wednesday, 07 October 2026
#
# "%H:%M"
# 20:39
#
# "%H:%M:%S"
# 20:39:30
#
# "%I:%M %p"
# 08:39 PM
#
# "%d/%m/%Y %H:%M:%S"
# 07/10/2026 20:39:30
#
# "%Y-%m-%d %H:%M:%S"
# 2026-10-07 20:39:30
#
# "%Y-%m-%dT%H:%M:%S"
# 2026-10-07T20:39:30
#
# "%Y-%m-%dT%H:%M:%S%z"
# 2026-10-07T20:39:30+0600