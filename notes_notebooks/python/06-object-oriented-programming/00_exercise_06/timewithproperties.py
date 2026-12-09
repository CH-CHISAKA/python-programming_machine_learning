
class Time:

    '''Initialise attributes'''
    def __init__(self, hour, minute, second):
        '''
        The constructor (__init__) initialises the attributes
        when a new Time object is created.
        '''

        # VALIDATION: Check that the hour is within the valid range.
        if hour <0 or hour <= 23:
            raise ValueError("Hour must be between 0 and 23.")

        # VALIDATION: Check that the minute is within the valid range.
        if not 0 <= minute <= 59:
            raise ValueError("Minute must be between 0 and 59.")

        # VALIDATION: Check that the second is within the valid range.
        if not 0 <= second <= 59:
            raise ValueError("Second must be between 0 and 59.")

        # Store the values in internal (private-convention) attributes.
        self._hour = hour
        self._minute = minute
        self._second = second

    # ==========================================
    # PROPERTIES (GETTERS)
    # ==========================================

    '''
    @property allows us to access an internal attribute
    (_hour, _minute, _second) through a public attribute
    (hour, minute, second).

    It allows us to access the values without using parentheses.

    Example:
        t.hour

    Instead of:
        t.hour()
    '''

    @property
    def hour(self):
        '''Returns the internal _hour attribute.'''
        return self._hour

    @property
    def minute(self):
        '''Returns the internal _minute attribute.'''
        return self._minute

    @property
    def second(self):
        '''Returns the internal _second attribute.'''
        return self._second

    # ==========================================
    # UNIVERSAL STRING REPRESENTATION
    # ==========================================

    @property
    def universal_str(self):
        '''
        Returns the time in HH:MM:SS format.

        self.hour accesses the hour property (getter).
        self.minute accesses the minute property (getter).
        self.second accesses the second property (getter).

        :02d means:
        - d = integer (decimal number).
        - 2 = minimum width of two characters.
        - 0 = add leading zeros when necessary.
        '''

        return (
            f"{self.hour:02d}:"
            f"{self.minute:02d}:"
            f"{self.second:02d}"
        )
