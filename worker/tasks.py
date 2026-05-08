import git
import os

def deploy_app(repo_url, app_name):
    path = f"/tmp/{app_name}"

    if os.path.exists(path):
        os.system(f"rm -rf {path}")

    git.Repo.clone_from(repo_url, path)

    print(f"Cloned {repo_url}")
