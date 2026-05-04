import logging
logger = logging.getLogger(__name__)
# level = logging.DEBUG
level = logging.INFO
# level = logging.WARN
logging.basicConfig(level=level)

from .comp import Comp  # pyright: ignore[reportUnusedImport]
from . import helper    # pyright: ignore[reportUnusedImport]
