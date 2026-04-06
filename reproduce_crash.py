import gc
import io
import av

def crash() -> None:
    buf = io.BytesIO()
    container = av.open(buf, mode="w", format="mp4")
    stream = container.add_stream("mpeg4", rate=24)
    stream.width = 320
    stream.height = 240
    stream.pix_fmt = "yuv420p"
    container.start_encoding()
    
    # Do NOT close so that container is freed through the GC
    # container.close()

crash()

# force GC collection to be sure it happens
gc.collect()
