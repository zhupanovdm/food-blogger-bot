from dataclasses import dataclass, fields


@dataclass(frozen=True)
class Limits:
    invite_ttl_seconds: int = 86400
    invite_label_chars: int = 64
    activation_per_invite_per_minute: int = 5
    activation_per_user_per_minute: int = 5
    activation_per_chat_per_minute: int = 5
    invalid_activation_total_per_minute: int = 30
    owner_events_per_minute: int = 30
    owner_pause_after_events_per_minute: int = 61
    group_pause_seconds: int = 900
    commands_per_group_per_minute: int = 12
    commands_per_user_per_minute: int = 6
    reports_per_group_per_minute: int = 2
    reports_total_per_minute: int = 30
    pending_meals_per_diary: int = 25
    preparations_per_diary_per_minute: int = 6
    analyses_per_diary_per_hour: int = 24
    analyses_total_per_hour: int = 120
    max_meal_photos: int = 10
    max_meal_photo_bytes: int = 16_000_000
    max_notes_per_meal: int = 32
    openai_max_output_tokens: int = 5000

    @classmethod
    def from_env(cls, env):
        values = {}
        for field in fields(cls):
            key = "FOOD_LOG_" + field.name.upper()
            if key not in env:
                continue
            try:
                value = int(env[key])
            except ValueError:
                value = 0
            if not 1 <= value <= 2_147_483_647:
                raise ValueError(f"{key} должен быть положительным целым числом до 2147483647.")
            values[field.name] = value
        limits = cls(**values)
        if limits.invite_label_chars > 256:
            raise ValueError("FOOD_LOG_INVITE_LABEL_CHARS должен быть не больше 256.")
        if limits.owner_pause_after_events_per_minute <= limits.owner_events_per_minute:
            raise ValueError("FOOD_LOG_OWNER_PAUSE_AFTER_EVENTS_PER_MINUTE должен быть больше "
                             "FOOD_LOG_OWNER_EVENTS_PER_MINUTE.")
        return limits


DEFAULT_LIMITS = Limits()
