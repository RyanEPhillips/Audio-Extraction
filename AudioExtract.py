from moviepy.editor import VideoFileClip

def extract_audio(video_file, output_audio_file):

    video = VideoFileClip(video_file) # load video file

    audio = video.audio # extract the audio
    
    audio.write_audiofile(output_audio_file) # write audio to specified file

    video.close() # Close after processing

input_video_file = r""# path to input video filer
output_audio_file = r"" # path to output change to .mp3

extract_audio(input_video_file, output_audio_file)

print("Audio extraction complete.")