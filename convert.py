import os as os
import sys as sys

ARG_TO_AUDIO_TYPE = {
    "-mp3" : "mp3",
    "-wav" : "wav"
}

def main():
    dir_to_run: str
    run_type: str = "mp3"
    is_mp4_found: bool = False
    for arg in sys.argv:
        if arg in ARG_TO_AUDIO_TYPE:
            run_type = ARG_TO_AUDIO_TYPE[arg]
        if arg.endswith(".mp4"):
            is_mp4_found = True
    
    if (not is_mp4_found) or (len(sys.argv) < 2):
        dir_to_run = input("Directory to convert all MP4s: ")
        if not is_mp4_found:
            run_type = get_run_type_at_runtime(run_type)

        convert_in_dir(dir_to_run, run_type)
    else:
        for arg in sys.argv:
            convert_in_dir(arg, run_type)

def get_run_type_at_runtime(run_type: str) -> str:
    run_type_choice: int = int(input(
        "1) MP3\n" +
        "2) WAV\n" +
        "Choice: "
    ))

    if run_type_choice == 2:
        run_type = ARG_TO_AUDIO_TYPE["-wav"]

    return run_type

def convert_in_dir(dir_to_run: str, run_type: str):
    if not os.path.isdir(dir_to_run):
        return

    original_path: str = os.getcwd()
    os.chdir(dir_to_run)

    for file in os.listdir():
        output_audio(file, run_type)

    os.chdir(original_path)

def output_audio(file: str, file_type: str):
    dot_idx: int = file.find(".mp4")
    if dot_idx == -1:
        return

    file_substr: str = file[0:dot_idx]
    extra_stuff: str = " "

    # NEED SPACE AT THE END FOR "extra_stuff" STRINGS
    if file_type == "wav":
        extra_stuff = "-vn -acodec pcm_s24le "

    run_cmd: str = f"ffmpeg -i \"{file}\"{extra_stuff}\"{file_substr}.{file_type}\""
    print(run_cmd)
    os.system(run_cmd)

if __name__ == "__main__":
    main()
