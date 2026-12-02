import logging
import os

# create logs folder if it does not exist
os.makedirs("reports", exist_ok=True)
#configure logging
logging.basicConfig(filename="reports/automation.log", level = logging.INFO, format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s', force=True)
logger = logging.getLogger("__name__")
