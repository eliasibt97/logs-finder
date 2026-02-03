import os
import re
from pathlib import Path
from dotenv import load_dotenv
from datetime import datetime
from logger import setup_logger

load_dotenv()
logger = setup_logger()
logger.info('Starting Execution')

SEARCH_DIR_ENV = os.getenv('SEARCH_DIR')
INPUTS_DIR_ENV = os.getenv('INPUTS_DIR')
OUTPUTS_DIR_ENV = os.getenv('OUTPUTS_DIR')

if not OUTPUTS_DIR_ENV:
  logger.error('OUTPUTS_DIR not set')
  raise Exception('OUTPUTS_DIR not set')

if not INPUTS_DIR_ENV:
  logger.error('INPUTS_DIR not set')
  raise Exception('INPUTS_DIR not set')

if not SEARCH_DIR_ENV:
  logger.error('SEARCH_DIR not set')
  raise Exception('SEARCH_DIR not set')

inputsDir = Path(INPUTS_DIR_ENV)
SEARCH_DIR = Path(SEARCH_DIR_ENV)
indexFile = SEARCH_DIR / 'index.txt'

OUTPUTS_DIR = Path(OUTPUTS_DIR_ENV)
OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)

outputFile = OUTPUTS_DIR / f'{datetime.now().strftime("%Y-%m-%d_%H-%M-%S")}.log'

if not indexFile.exists():
  logger.error('index.txt not found')
  raise Exception('index.txt not found')

logger.info(f"Processing index search file: {indexFile}")
searchVals = []
searchRegEx = re.compile(r'magper(\d+)')
numberRegex = re.compile(r'\b\d+\b')
with indexFile.open() as f:
  for line in f:
    line = line.strip()
    if line:
      match = searchRegEx.search(line)
      if match:
        searchVals.append(match.group(1))

logger.info(f"Search values: {searchVals}")
logger.info(f"Using {outputFile} as output file")
matchedCounter = 0
with outputFile.open('w', encoding='utf-8', errors='ignore') as outFile:
  logger.info(f"Opening log files")
  for log_file in inputsDir.glob('*.log'):
    logger.info(f"Processing {log_file}")
    with log_file.open(encoding='utf-8', errors='ignore') as lf:
      for line_number, line in enumerate(lf, start=1):
        numbersInLine = numberRegex.findall(line)
        for number in numbersInLine:
          if number in searchVals:
            matchedCounter += 1
            outFile.write(line)

logger.info(f"Done. Matched {matchedCounter} lines")
