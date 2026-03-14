import os
import json
import logging

def load_config(env):
    try:
        config_str = os.getenv(f"CONFIG_{env.upper()}")
        if config_str:
            return json.loads(config_str)
        
        
        # fall back with the localfile
        with open(f"config/config.{env}.json") as f:
            return json.load(f)
    except Exception as e:
        logging.error(f"Failed to load config for {env}: {e}")
        return {}
    
if __name__ == '__main__':
    config = load_config('sit')
    print(config)
        