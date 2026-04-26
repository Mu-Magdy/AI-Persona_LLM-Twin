from qdrant_client import QdrantClient, models
from qdrant_client.http.models import Batch, Distance, VectorParams

import core.logger_utils as logger_utils
from core.config import settings