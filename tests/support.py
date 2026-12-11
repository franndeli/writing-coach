import os

TEST_GIT_IDENTITY = {
    "GIT_AUTHOR_NAME": "Test Writer",
    "GIT_AUTHOR_EMAIL": "writer@example.com",
    "GIT_COMMITTER_NAME": "Test Writer",
    "GIT_COMMITTER_EMAIL": "writer@example.com",
}


def use_test_git_identity() -> None:
    os.environ.update(TEST_GIT_IDENTITY)
