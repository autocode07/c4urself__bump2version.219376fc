import re
import datetime


class NumericFunction(object):

    """
    This is a class that provides a numeric function for version parts.
    It simply starts with the provided first_value (0 by default) and
    increases it following the sequence of integer numbers.

    The optional value of this function is equal to the first value.

    This function also supports alphanumeric parts, altering just the numeric
    part (e.g. 'r3' --> 'r4'). Only the first numeric group found in the part is
    considered (e.g. 'r3-001' --> 'r4-001').
    """

    FIRST_NUMERIC = re.compile('([^\d]*)(\d+)(.*)')

    def __init__(self, first_value=None):

        if first_value is not None:
            try:
                part_prefix, part_numeric, part_suffix = self.FIRST_NUMERIC.search(
                    first_value).groups()
            except AttributeError:
                raise ValueError(
                    "The given first value {} does not contain any digit".format(first_value))
        else:
            first_value = 0

        self.first_value = str(first_value)
        self.optional_value = self.first_value

    def bump(self, value):
        part_prefix, part_numeric, part_suffix = self.FIRST_NUMERIC.search(
            value).groups()
        bumped_numeric = int(part_numeric) + 1

        return "".join([part_prefix, str(bumped_numeric), part_suffix])


class ValuesFunction(object):
    """
    This is a class that provides a values list based function for version parts.
    It is initialized with a list of values and iterates through them when
    bumping the part.

    The default optional value of this function is equal to the first value,
    but may be otherwise specified.

    When trying to bump a part which has already the maximum value in the list
    you get a ValueError exception.
    """

    def __init__(self, values, optional_value=None, first_value=None):
        """TODO: Implement this function"""
        if not values:
            raise ValueError("Values list cannot be empty")
        
        self.values = list(values)
        
        if optional_value is not None:
            self.optional_value = optional_value
        else:
            self.optional_value = self.values[0]

    def bump(self, value):
        """TODO: Implement this function"""
        try:
            current_index = self.values.index(value)
        except ValueError:
            raise ValueError("Value '{}' not found in values list".format(value))
        
        if current_index >= len(self.values) - 1:
            raise ValueError("Cannot bump '{}' - it is already at the maximum value".format(value))
        
        return self.values[current_index + 1]

