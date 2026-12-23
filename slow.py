import time, markdown

text = " ".join(f"[link {i}](https://example.com/{i})" for i in range(1000))

start = time.perf_counter()
markdown.markdown(text)
print(f"1,000 links converted in {time.perf_counter() - start:.2f} seconds")
