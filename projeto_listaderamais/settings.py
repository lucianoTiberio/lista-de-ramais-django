from pathlib import Path
from dotenv import load_dotenv
import os
load_dotenv()

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/6.0/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.getenv('SECRET_KEY')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.getenv('DEBUG') == 'True'

ALLOWED_HOSTS = []


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'app_listaderamais',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'projeto_listaderamais.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'projeto_listaderamais.wsgi.application'


# Database
# https://docs.djangoproject.com/en/6.0/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Password validation
# https://docs.djangoproject.com/en/6.0/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/6.0/topics/i18n/

LANGUAGE_CODE = 'pt-br'

TIME_ZONE = 'America/Sao_Paulo'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/6.0/howto/static-files/

STATIC_URL = 'static/'


# REDIRECIONAMENTOS DO SISTEMA DE LOGIN
LOGIN_REDIRECT_URL = 'home' # Para onde ir após logar com sucesso
LOGOUT_REDIRECT_URL = 'home'  # Para onde ir após sair do sistema
LOGIN_URL = 'login'

#-----------------------------------------------------------------------------------------
#configuração dos logs

# Garante que o caminho base do projeto está correto
BASE_DIR = Path(__file__).resolve().parent.parent

# 1. Dizemos ao Django para criar a pasta 'log' automaticamente se ela não existir!
LOGS_DIR = os.path.join(BASE_DIR, 'app_listaderamais', 'log')
os.makedirs(LOGS_DIR, exist_ok=True)

# 2. A configuração nativa de LOGGING do Django
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,  # Permite que os logs originais do Django também funcionem

    # FORMATTERS: Como o texto vai aparecer
    'formatters': {
        'padrao': {
            'format': '%(asctime)s - %(levelname)s - %(message)s'
        },
    },

    # HANDLERS: Para onde o log vai ser enviado
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'padrao',
        },
        'arquivo': {
            # Esse handler gira o arquivo automaticamente e apaga os velhos
            'class': 'logging.handlers.TimedRotatingFileHandler',
            'filename': os.path.join(LOGS_DIR, 'app_listaderamais.log'),
            'when': 'D',  # Gira o arquivo diariamente (Days)
            'interval': 1,  # A cada 1 dia
            'backupCount': 30,  # Guarda no máximo 30 arquivos (apaga o mais velho automaticamente!)
            'formatter': 'padrao',
            'encoding': 'utf-8',  # Garante que os acentos fiquem corretos
        },
    },

    # LOGGERS: Quem vai escutar
    'loggers': {
        # O vazio '' significa que ele vai capturar os logs de QUALQUER arquivo do seu projeto
        '': {
            'handlers': ['console', 'arquivo'],
            'level': 'INFO',
        },
    },
}