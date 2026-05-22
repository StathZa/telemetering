#------------------------ Main Script dependencies section and environment configuration ---------------------------

# Basic imports
import re, sys, os, time
from dataclasses import dataclass
from functools import partial
from typing import Optional, Union

# Load environment variables
from dotenv import load_dotenv, dotenv_values

# Events Logging
import logging
from logging.handlers import RotatingFileHandler

# Path utilities
from glob import glob
from pathlib import Path

# Date and dataframe manipulation
from datetime import datetime, date
import pandas as pd
import numpy as np

# progress bar
from tqdm import tqdm

# Vertica connector
import vertica_python
from vertica_python import connect,errors
from vertica_python.errors import QueryError

# Filter out warnings
if not sys.warnoptions:
    import warnings
    warnings.simplefilter('ignore')

# Concurrency
import multiprocessing as mp

# MIME Application
import smtplib

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication