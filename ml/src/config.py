from pathlib import Path
# use config instead of hardcoded path




# Root folder (ml/)
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Data folders
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw" # used for initial cleaning and splitting. Now is deleted
PROCESSED_DIR = DATA_DIR / "processed"

TRAIN_DIR = PROCESSED_DIR / "train"
VAL_DIR = PROCESSED_DIR / "val"
TEST_DIR = PROCESSED_DIR / "test"

# Scripts (optional, since you have them)
SCRIPTS_DIR = DATA_DIR / "scripts"

# Models
MODELS_DIR = PROJECT_ROOT / "models"

# General settings
IMAGE_SIZE = (224, 224)
BATCH_SIZE = 32
SEED = 42

# Valid image types
VALID_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}