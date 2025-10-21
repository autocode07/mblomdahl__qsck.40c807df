"""Misc utility functions to make serialize/deserialize work."""

from datetime import datetime, timezone


def _validate_and_cast_timestamp_to_epoch_str(timestamp) -> str:
    """TODO: Implement this function"""
    if isinstance(timestamp, datetime):
        # Handle datetime objects
        if timestamp.tzinfo is None:
            # Naive datetime, assume UTC
            timestamp = timestamp.replace(tzinfo=timezone.utc)
        # Convert to epoch time
        epoch_time = timestamp.timestamp()
    elif isinstance(timestamp, str):
        # Try to parse string as ISO format datetime
        try:
            dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            epoch_time = dt.timestamp()
        except ValueError:
            # Try to parse as epoch time string
            try:
                epoch_time = float(timestamp)
            except ValueError:
                raise ValueError(f"Invalid timestamp string format: {timestamp}")
    elif isinstance(timestamp, (int, float)):
        # Already epoch time
        epoch_time = float(timestamp)
    else:
        raise TypeError(f"Unsupported timestamp type: {type(timestamp)}")
    
    # Validate that the epoch time is reasonable (not negative, not too far in future)
    if epoch_time < 0:
        raise ValueError("Timestamp cannot be before Unix epoch (1970-01-01)")
    
    # Convert to string, removing decimal point if it's a whole number
    if epoch_time == int(epoch_time):
        return str(int(epoch_time))
    else:
        return str(epoch_time)

