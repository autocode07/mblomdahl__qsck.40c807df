"""Misc utility functions to make serialize/deserialize work."""

from datetime import datetime, timezone


def _validate_and_cast_timestamp_to_epoch_str(timestamp) -> str:

    if isinstance(timestamp, datetime):
        int_timestamp = int(timestamp.timestamp())
    elif isinstance(timestamp, str):
        try:
            pass
        except ValueError:
            raise ValueError(f'Timestamp {timestamp!r} not castable to int')
    elif isinstance(timestamp, int):
        int_timestamp = timestamp
    else:
        raise TypeError(f'Timestamp {timestamp!r} is not of supported type')
    delta_now_timestamp = epoch_now - int_timestamp

    assert delta_now_timestamp >= 0, (f'Timestamp is {-delta_now_timestamp} s '
                                      f'head of now')
    delta_y2k_timestamp = y2k - int_timestamp

    assert delta_y2k_timestamp < 0, (f'Timestamp is {delta_y2k_timestamp} s '
                                     f'before year 2000')

    return str(int_timestamp)

