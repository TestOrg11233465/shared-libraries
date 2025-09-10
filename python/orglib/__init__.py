"""
OrgLib - Shared library for organization projects

This package provides common utilities, authentication, and database
functions used across organization projects.
"""

__version__ = "0.1.0"
__author__ = "TestOrg11233465"

from .auth import AuthManager
from .utils import Logger, ConfigManager
from .database import DatabaseManager

__all__ = ["AuthManager", "Logger", "ConfigManager", "DatabaseManager"]
