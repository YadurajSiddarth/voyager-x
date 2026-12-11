
class CommandValidator:

    def __init__(self):
        self.schemas = {}

    def register_schema(
        self,
        name: str,
        required_parameters: dict = None,
        optional_parameters: dict = None
    ):
        """Register the expected parameters for a command."""

        self.schemas[name.upper()] = {
            "required": required_parameters or {},
            "optional": optional_parameters or {}
        }

    def validate(self, command):

        schema = self.schemas.get(command.name)

        # Check whether the command is registered
        if schema is None:
            return False, f"Unknown command: {command.name}"

        parameters = command.parameters

        required = schema["required"]
        optional = schema["optional"]

        # Check for missing parameters
        for parameter in required:
            if parameter not in parameters:
                return False, f"Missing parameter: {parameter}"

        # Check for unexpected parameters
        allowed = set(required) | set(optional)
        unexpected = set(parameters) - allowed

        if unexpected:
            return False, f"Unexpected parameters: {unexpected}"

        # Check parameter types
        for name, value in parameters.items():

            expected_type = required.get(
                name, optional.get(name)
            )

            if type(value) is not expected_type:
                return False, (
                    f"Invalid type for {name}. "
                    f"Expected {expected_type.__name__}"
                )

        return True, "Command validation successful"
