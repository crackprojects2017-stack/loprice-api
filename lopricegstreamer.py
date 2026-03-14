from threading import Thread
from time import sleep
from itemsmodel import StreamModel
import gi

import aiofiles

gi.require_version("Gst", "1.0")
from gi.repository import Gst, GLib




main_loop = GLib.MainLoop()



async def streamerapplication(stream: StreamModel):
    
    Gst.init()
    path = f"/var/www/manager.loprice.co.tz/html/media/streams/{stream.filename}"
   
    pipestring = f"filesrc location={path} ! decodebin ! videoconvert ! x264enc tune=zerolatency ! rtph264pay ! udpsink host=104.131.186.51 port={stream.videoport} blocksize=65536 \
    filesrc location={path} ! decodebin ! audioconvert ! audioresample ! audio/x-raw,channels=1,rate=16000 ! opusenc bitrate=20000 ! rtpopuspay ! udpsink host=104.131.186.51 port={stream.audioport} blocksize=65536" 
    
    
    pipeline = Gst.parse_launch(pipestring)
                    
    pipeline.set_state(Gst.State.PLAYING)

    main_loop_thread = Thread(target=main_loop.run, daemon=True)
    main_loop_thread.start()
    return pipeline.get_state(Gst.CLOCK_TIME_NONE)
    
    
    
    
    
async def streamerapplication2(stream: StreamModel):
    
    path = f"/var/www/manager.loprice.co.tz/html/media/streams/{stream.filename}"
    async with aiofiles.open(path, 'rb') as file:
        while chunk := await file.read(1024):
            yield chunk