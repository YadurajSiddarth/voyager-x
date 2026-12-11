
from typing import Callable

from voyager_x.commands.command import Command, CommandStatus


class CommandExecutor:

    def __init__(self):
        self.handlers: dict[str, Callable] = {}

    def register_command(self, name: str, handler: Callable):
        """Register a function to handle a spacecraft command."""

        self.handlers[name.upper()] = handler

    def execute(self, command: Command) -> Command:

        # Prevent executing the same command twice
        if command.status != CommandStatus.PENDING:
            return command

        # Check whether the command exists
        handler = self.handlers.get(command.name)

        if handler is None:
            command.status = CommandStatus.REJECTED
            command.result = f"Unknown command: {command.name}"
            return command

        # Begin execution
        command.status = CommandStatus.EXECUTING

        try:
            result = handler(**command.parameters)

            command.status = CommandStatus.SUCCESS
            command.result = str(result)

        except Exception as error:
            command.status = CommandStatus.FAILED
            command.result = str(error)

        return command
