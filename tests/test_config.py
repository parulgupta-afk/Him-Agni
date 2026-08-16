from him_agni.config import load_config

def test_config():
    c = load_config()
    assert c["region"]["name"] == "himachal_pradesh"
    assert c["grid"]["width"] == 128
    assert c["grid"]["height"] == 128
