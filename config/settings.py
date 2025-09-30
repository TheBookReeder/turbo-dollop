"""
Centralized settings management using Pydantic.
"""

from typing import List

# Pydantic V2 imports
from pydantic import BaseModel, Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppSettings(BaseSettings):
    """Application settings."""
    model_config = SettingsConfigDict(env_prefix="APP_")

    name: str = "AML Alert Scoring System"
    version: str = "1.0.0"
    environment: str = "development"
    scorer_name: str = "AML-System"


class DenodoSettings(BaseSettings):
    """Denodo-specific settings."""
    model_config = SettingsConfigDict(env_prefix="DENODO_")

    server: str = Field("my-server", alias="SERVER")
    port: int = 9999
    database: str = Field("my-db", alias="SERVER")
    username: str = Field("username", alias="USER")
    password: str = Field("password", alias="PASSWORD")
    ssl: bool = True
    driver_path: str = "drivers/denodo-vdp-jdbcdriver.jar"

# TODO get real creds (and put them in .env)
class SqlServerSettings(BaseSettings):
    """SQL Server-specific settings."""
    model_config = SettingsConfigDict(env_prefix="SQL_")

    host: str = Field("my-sql-server", alias="HOST")
    port: int = 4802
    database: str = Field("my-db", alias="DB")
    username: str = Field("username", alias="USER")
    password: str = Field("password", alias="PASSWORD")
    schema_name: str = Field("dbo", alias="SCHEMA")

# TODO: put real creds here also (and put them in .env)
class ADLSSettings(BaseSettings):
    """Azure Data Lake Storage settings."""
    model_config = SettingsConfigDict(env_prefix="ADLS_")

    account_name: str = Field("adls", alias="ACCOUNT_NAME")
    file_system: str = Field("azure", alias="FILE_SYSTEM")
    directory: str = "aml-predictions"
    mount_path: str = "/mnt/adls"


class ModelSettings(BaseSettings):
    """Model configuration settings."""
    model_config = SettingsConfigDict(env_prefix="MODEL_")

    path: str = "models/xgb_model.p"
    threshold: float = 0.80
    version: str = "1.0"
    ohe_path: str = "models/ohe_obj.p"
    expected_columns_path: str = "models/expected_columns.pkl"
    columns_to_drop_path: str = "models/columns_to_drop.pkl"


class ProcessingSettings(BaseSettings):
    """Data processing settings."""
    model_config = SettingsConfigDict(env_prefix="PROCESSING_")

    batch_size: int = 10000
    max_rows: int = 100000
    missing_threshold: float = 0.95
    parallel_workers: int = Field(4, alias="MAX_WORKERS")


class FeatureSettings(BaseModel):  # This can be a BaseModel as it has no env vars
    """Feature engineering settings."""
    categorical_columns: List[str] = [
        "customer_categorization", "alert_risk_category", "classification_type",
        "account_value", "account_type_category", "loan_desc"
    ]
    metadata_columns: List[str] = ["party_key", "alert_id", "p49", "alert_date"]
    output_columns: List[str] = [
        "scoring_id", "party_key", "alert_id", "alert_description", "prediction_label",
        "prediction_probability", "confidence_level", "alert_date", "model_name",
        "model_version", "scoring_timestamp", "scored_by"
    ]
    explanation_columns: List[str] = [
        "explanation_id", "party_key", "alert_id", "feature_name", "feature_value",
        "contribution_score", "explanation_method", "alert_date", "model_name",
        "model_version", "scoring_timestamp"
    ]


class ConfidenceSettings(BaseSettings):
    """Confidence level settings."""
    model_config = SettingsConfigDict(env_prefix="CONFIDENCE_")

    low_threshold: float = Field(0.80, alias="LOW")
    high_threshold: float = Field(0.90, alias="HIGH")


class ExplanationSettings(BaseSettings):
    """Model explanation settings."""
    model_config = SettingsConfigDict(env_prefix="EXPLANATIONS_")

    enabled: bool = True
    top_n: int = 7
    method: str = "SHAP"


class LoggingSettings(BaseSettings):
    """Logging configuration."""
    model_config = SettingsConfigDict(env_prefix="LOG_")

    level: str = "INFO"
    format: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    file: str = "logs/aml_inference.log"
    max_size: int = 10485760  # 10MB
    backup_count: int = 5


class MonitoringSettings(BaseSettings):
    """Monitoring configuration."""
    model_config = SettingsConfigDict(env_prefix="MONITORING_")

    enabled: bool = True
    metrics_port: int = 8000
    health_check_interval: int = 60


class Settings(BaseSettings):
    """Main settings container."""
    # This model_config will load the .env file for all nested models
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    denodo: DenodoSettings = DenodoSettings()
    sql_server: SqlServerSettings = SqlServerSettings()
    app: AppSettings = AppSettings()
    adls: ADLSSettings = ADLSSettings()
    model: ModelSettings = ModelSettings()
    processing: ProcessingSettings = ProcessingSettings()
    features: FeatureSettings = FeatureSettings()
    confidence: ConfidenceSettings = ConfidenceSettings()
    explanations: ExplanationSettings = ExplanationSettings()
    logging: LoggingSettings = LoggingSettings()
    monitoring: MonitoringSettings = MonitoringSettings()

    @field_validator('app')
    def validate_environment(cls, v: AppSettings) -> AppSettings:
        """Validate environment setting."""
        valid_envs = ['development', 'staging', 'production']
        if v.environment not in valid_envs:
            raise ValueError(f"Environment must be one of {valid_envs}")
        return v