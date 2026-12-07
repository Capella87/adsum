# Ad Sum - Boilerplate for Django 6
Ad Sum(AD-sum); **I am present** in Latin.

This project is my boilerplate code for future Django projects based on Django 6.1. It also contains a sample app and a sample API endpoint.

## Requirements
* Python 3.14 or later (Following Django's requirements)
* PostgreSQL 18 or later

## Environment Variables
### Mandatory
* `DJANGO_SETTINGS_MODULE` (**OS environment variables** and .env) - The Django settings module to use. I've separated settings file into multiple files for modes. The default value is `config.settings.development`. In container environment, you MUST set this value on .env. In bare-metal, you should set this value in your OS environment variables manually.
* `DEBUG` (.env) - The debug mode for Django. The default value is `False`.
* `DJANGO_LOG_LEVEL` (.env) - The log level for Django. The default value is `INFO`.
* `SECRET_KEY` (.env) - The secret key for Django. You MUST set this value, otherwise the app won't work at all. You can generate a secret key using the following command with venv activated: `python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'`.
* `DB_HOST` (.env) - The database host. The default value is `localhost`.
* `DB_PORT` (.env) - The database port. The default value is `5432`.
* `DB_NAME` (.env) - The database name. The default value is `adsum`.
* `DB_USER` (.env) - The database user. The default value is `manager`.
* `DB_PASSWORD` (.env) - The database password. The default value is an empty value. You MUST set this value, otherwise the app won't work at all.
* `ALLOWED_HOSTS` (.env) - The allowed hosts for Django. The default value is an empty value. You MUST set this value, otherwise the app won't work at all.
* `APP_TRUSTED_ORIGINS` (.env) - The trusted origins for Django CSRF protection. The default value is an empty list. You can set this to a comma-separated list of trusted origins, e.g., `localhost,https://example.com`.

### Optional
* `CUSTOM_ENV_NAME` (OS environment variables) - The name of the environment file to use. The default value is `.env`.
* `DB_TEST_NAME` (.env) - The database name for testing. The default value is `adsum_test`.
* `TIMEZONE` (.env) - The timezone for Django. The default value is `UTC`.
* `LOG_DIR` (.env) - The directory for log files. The default value is `logs/` under the project root.
* `LOG_BACKUP_COUNT` (.env) - The maximum number of past monthly log files kept per log (the current month's file is not counted). `0` disables the limit. The default value is `12`.
* `LOG_RETENTION_MONTHS` (.env) - Past monthly log files older than this many months are deleted. `0` disables the limit. The default value is `12`.

Log files are rotated monthly: `django.log` is written as `logs/django.YYYY-MM.log` (month in `TIMEZONE`), and a new file starts at the first record of each month.

Below 3 variables are used for PostgreSQL image's own entrypoint. These are for Dev container support. You MUST set these values when using Dev container.
* `POSTGRES_DB` (.env) - The database name for PostgreSQL.
* `POSTGRES_USER` (.env) - The database user for PostgreSQL.
* `POSTGRES_PASSWORD` (.env) - The database password for PostgreSQL.

### Others

You MUST set two configurations for Hypercorn in `hyperconfig.toml` file. The default values are `debug = true` and `use_reload = true`. It is highly recommended to set these values to `false` in production.

## Roadmap
* [ ] Structured API response
* [x] OpenAPI Documentation with `drf-spectacular`
* [ ] Simple CI/CD with GitHub Actions
* [ ] Sample **Testing** with `pytest` and `pytest-django`
* [ ] Rate Limiting
* [ ] **Authentication and Authorization** with AllAuth or dj-rest-auth
* [x] CORS Protection
* [x] Docker Support
* [x] DevContainer Support

## References
* [Django settings](https://docs.djangoproject.com/en/6.0/topics/settings/)
* [Django Project Structure Best Practices: A Production-Ready Guide](https://dev.to/alansomathew/django-project-structure-best-practices-a-production-ready-guide-3io3)
* [Django REST Framework Settings](https://www.django-rest-framework.org/api-guide/settings)

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

© 2026-2027 Capella87