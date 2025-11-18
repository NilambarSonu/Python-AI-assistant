# test_ssl.py
import time, ssl, certifi, os

print("Python:", os.sys.version)
print("certifi.where():", certifi.where())

start = time.time()
try:
    ctx = ssl.create_default_context(cafile=certifi.where())
    print("Created SSL context OK")
except Exception as e:
    print("Exception creating SSL context:", type(e).__name__, e)
finally:
    print("Elapsed:", time.time() - start)
