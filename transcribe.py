import whisper
import argparse
import os
import datetime
import warnings

# Suppress FP16 warning on CPU
warnings.filterwarnings("ignore", message="FP16 is not supported on CPU; using FP32 instead")

def format_timestamp(seconds):
    """
    SRT形式のタイムスタンプに変換する
    HH:MM:SS,mmm
    """
    td = datetime.timedelta(seconds=seconds)
    # マイクロ秒をミリ秒に変換
    total_seconds = int(td.total_seconds())
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60
    milliseconds = int(td.microseconds / 1000)
    
    return f"{hours:02}:{minutes:02}:{seconds:02},{milliseconds:03}"

def generate_srt_content(result):
    """
    Whisperの結果からSRT形式の文字列を生成する
    """
    srt_content = []
    for i, segment in enumerate(result["segments"], start=1):
        start = format_timestamp(segment["start"])
        end = format_timestamp(segment["end"])
        text = segment["text"].strip()
        
        srt_content.append(f"{i}")
        srt_content.append(f"{start} --> {end}")
        srt_content.append(f"{text}\n")
    
    return "\n".join(srt_content)

def transcribe_video(video_path, model_name="small", output_format="srt", language="ja", output_path=None):
    print(f"Loading model '{model_name}'...")
    model = whisper.load_model(model_name)
    
    print(f"Transcribing '{video_path}' (Language: {language})...")
    result = model.transcribe(
        video_path,
        language=language,
        condition_on_previous_text=False,
        no_speech_threshold=0.6,
        logprob_threshold=-1.0,
    )
    
    content = ""
    if output_format == "srt":
        content = generate_srt_content(result)
        
    if output_path:
        print(f"Writing to '{output_path}'...")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)
        print("Done!")
    
    return content

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Transcribe video to SRT using OpenAI Whisper")
    parser.add_argument("video_path", help="Path to the video file")
    parser.add_argument("--model", default="small", help="Whisper model size (tiny, base, small, medium, large)")
    parser.add_argument("--language", default="ja", help="Language code (default: ja)")
    
    args = parser.parse_args()
    
    args = parser.parse_args()
    
    if not os.path.exists(args.video_path):
        print(f"Error: File not found: {args.video_path}")
    else:
        # CLIの場合は元の動作と同じく、入力ファイルと同じ場所に保存する
        base_name = os.path.splitext(os.path.basename(args.video_path))[0]
        default_output = os.path.join(os.path.dirname(args.video_path), f"{base_name}.srt")
        transcribe_video(args.video_path, model_name=args.model, language=args.language, output_path=default_output)
