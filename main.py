class Logger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Logger, cls).__new__(cls)
        return cls._instance

    def __init__(self):
        self.logs = []
        self.log-Level = 'DEBUG'

    def set_log_level(self, level):
        self.log_level = level

    def debug(self, message):
        if self.log_level == 'DEBUG':
            self.logs.append({'level': 'DEBUG', 'message': message})

    def info(self, message):
        if self.log_level in ['DEBUG', 'INFO']:
            self.logs.append({'level': 'INFO', 'message': message})

    def warning(self, message):
        if self.log_level in ['DEBUG', 'INFO', 'WARNING']:
            self.logs.append({'level': 'WARNING', 'message': message})

    def error(self, message):
        if self.log_level in ['DEBUG', 'INFO', 'WARNING', 'ERROR']:
            self.logs.append({'level': 'ERROR', 'message': message})

    def get_logs(self):
        return self.logs

    def clear_logs(self):
        self.logs = []

class LogLevel:
    DEBUG = 'DEBUG'
    INFO = 'INFO'
    WARNING = 'WARNING'
    ERROR = 'ERROR'

def main():
    logger = Logger()
    logger.debug('This is a debug message')
    logger.info('This is an info message')
    logger.warning('This is a warning message')
    logger.error('This is an error message')
    print(logger.get_logs())
    logger.clear_logs()
    print(logger.get_logs())

if __name__ == '__main__':
    main()