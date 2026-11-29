from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import URL


class AppSettings(BaseSettings):
    drivername: str
    password: str
    host: str
    port: str
    database: str
    username: str
    algorithm: str
    access_token_expiry_days: int = 2
    access_token_key: SecretStr
    audience: str
    issuer: str
    maximum_image_file_size: int = 1024 * 1024 * 5

    # for the database connection
    @property
    def database_url(self):
        return URL.create(
            drivername=self.drivername,
            username=self.username,
            host=self.host,
            database=self.database,
            password=self.password,
            port=self.port,
        )

    model_config = SettingsConfigDict(
        env_file=".env", validate_default=False, env_ignore_empty=True, extra="ignore"
    )


AppSettings = AppSettings()
