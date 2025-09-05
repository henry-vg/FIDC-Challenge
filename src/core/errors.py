class DomainError(Exception):
    ...


class BusinessRuleError(DomainError):
    ...


class NotFoundError(DomainError):
    ...


class NotConfiguredError(DomainError):
    ...


class ExternalServiceError(DomainError):
    ...
