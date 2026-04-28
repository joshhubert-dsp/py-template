from hypothesis import given
from hypothesis import strategies as st
from pytest_cookies.plugin import Cookies

# valid kebab case names:
# start with a letter
# have alphanumeric characters afterwards
# have exactly one hiphen between words
# have any number of hiphen separated blocks
VALID_PATTERN = r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$"
# negative lookahead to the end of the string, ie, all strings which
# don't match the valid pattern.
INVALID_PATTERN = f"^(?!{VALID_PATTERN})$"


@given(st.from_regex(INVALID_PATTERN))
def test_project_name_kebab_only(cookies_session: Cookies, invalid_name):
    result = cookies_session.bake(extra_context={"project_name": invalid_name})

    assert result.exit_code != 0
    assert result.exception is not None


def test_build_w_default_module_name(cookies_session: Cookies):
    result = cookies_session.bake(extra_context={"project_name": "hello-world"})
    print(result.exception)

    assert result.exit_code == 0
    assert result.exception is None, f"{result.exception}"

    assert result.project_path.name == "hello-world"
    assert result.project_path.is_dir()
    src = result.project_path / "src"
    module_path = src / "hello_world"
    assert module_path.exists()
    assert module_path.is_dir()
    assert not (src / "hello-world").exists()


def test_project_snake_fails(cookies: Cookies):
    result = cookies.bake(extra_context={"project_name": "hello_world"})
    assert result.exit_code == -1


def test_module_kebab_fails(cookies: Cookies):
    result = cookies.bake(
        extra_context={"project_name": "hello-world", "module_name": "hello-world"}
    )
    assert result.exit_code == -1
