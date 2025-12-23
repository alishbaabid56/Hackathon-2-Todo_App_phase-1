#!/usr/bin/env python3
"""
Main entry point for the Todo CLI application
"""
from src.cli.todo_cli import TodoCLI


def main():
    """Application entry point"""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()