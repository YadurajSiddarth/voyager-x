
from typing import Callable

from voyager_x.commands.command import Command, CommandStatus
from voyager_x.commands.validator import CommandValidator


class CommandExecutor:

    def __init__(self):
        self.handlers: dict[str, Callable] = {}
        self.validator = CommandValidator()

    def register_command(
        self,
        name: str,
        handler: Callable,
        required_parameters: dict = None,
        optional_parameters: dict = None
    ):
        """Register a spacecraft command and its validation schema."""

        command_name = name.upper()

        self.handlers[command_name] = handler

        self.validator.register_schema(
            command_name,
            required_parameters,
            optional_parameters
        )

    def execute(self, command: Command) -> Command:

        # Prevent duplicate execution
        if command.status != CommandStatus.PENDING:
            return command

        # Validate the command
        is_valid, message = self.validator.validate(command)

        if not is_valid:
            command.status = CommandStatus.REJECTED
            command.result = message
            return command

        # Execute the registered handler
        handler = self.handlers[command.name]

        command.status = CommandStatus.EXECUTING

        try:
            result = handler(**command.parameters)

            command.status = CommandStatus.SUCCESS
            command.result = str(result)

        except Exception as error:
            command.status = CommandStatus.FAILED
            command.result = str(error)

        return command
