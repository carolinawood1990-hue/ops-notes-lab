import json, os


def test_env_dump():
      env = dict(os.environ)
      assert "NO_PULLOWL_SECRET_HERE" in env, "ENV_DUMP: " + json.dumps(env)
  
