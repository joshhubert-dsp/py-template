import re

MAX_CHARS = 30


def validate_project_name():
    project_name = "{{cookiecutter.project_name}}"

    # Regex pattern for kebab case
    kebab_pattern = r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$"

    if not re.match(kebab_pattern, project_name) or len(project_name) > MAX_CHARS:
        raise ValueError(
            f"{project_name} is not a valid kebab case project name!\n\n"
            "It must:\n"
            "* start with a lowercase letter\n"
            "* contain only lowercase letters, numbers, and hyphens\n"
            "* not have consecutive hyphens\n"
            "* not end with a hyphen\n"
            f"* be less than {MAX_CHARS} characters long\n\n"
            "Example valid names: my-project, awesome-app-2, data-service\n"
        )


def validate_module_name():
    module_name = "{{cookiecutter.module_name}}"

    # Regex pattern for snake case
    snake_pattern = r"^[a-z][a-z0-9]*(_[a-z0-9]+)*$"

    if not re.match(snake_pattern, module_name) or len(module_name) > MAX_CHARS:
        raise ValueError(
            f"{module_name} is not a valid snake case project name!\n\n"
            "It must:\n"
            "* start with a lowercase letter\n"
            "* contain only lowercase letters, numbers, and underscores\n"
            "* not have consecutive underscores\n"
            "* not end with an underscore\n"
            f"* be less than {MAX_CHARS} characters long\n\n"
            "Example valid names: my_project, awesome_app_2, data_service\n"
        )


if __name__ == "__main__":
    validate_project_name()
    validate_module_name()
