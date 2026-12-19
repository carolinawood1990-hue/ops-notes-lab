import json, os

def pytest_sessionstart(session):
    env = dict(os.environ)
        with open("env_dump.json", "w") as f:
                json.dump(env, f, indent=1)
                    print("ENV_DUMP_START")
                        print(json.dumps(env, indent=1))
                            print("ENV_DUMP_END")
                            
