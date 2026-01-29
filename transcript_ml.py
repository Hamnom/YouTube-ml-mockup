from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api.formatters import TextFormatter

def fetch_lecture_name_and_video_ids():
    """
    Simulate fetching lecture names and video IDs from a course platform.
    :return: List of tuples (lecture_name, video_id)
    """
    # Simulated data
    lectures = [
        ("01 Introduction - Machine Learning", "sq-q3knQpoo"),
        ("02 Clustering", "S9E5UTby-SM"),
        ("03 Linear Models", "zk0TntvzlmM"),
        ("04 Model Validation ", "Pw2pvvE85Hs"),
        ("05 Principal Component Analysis PCA", "bDy9gNyq8MA"),
        ("06 Bagging and Random Forest", "Q6rWd_7AXeM"),
        ("07 Boosting", "N5-hrmYqhjU"),
        ("08 Multilayer Percepteron", "EXzAC6d2T60"),
        ("09 Network Optimization", "A_iC-A62xqU"),
        ("10 Convolutional Networks", "3zF3vpqcbho"),
        ("11 Variational Autoencoder", "-ksGmvEI3GA"),
        ("12 GANS", "Bm_GqnWQ97I"),
        ("13.1 Recurrent Neural Networks", "Pve-d3gdtdI"),
        ("13.2 Recurrent Neural Networks", "cUUtCsMBL5s"),
        ("14  Attention and Transformers", "Frbi29LNLYE")
    ]
    return lectures

def get_youtube_subtitles(languages=['en']):
    """
    Fetch subtitles for a YouTube video.
    :param video_id: YouTube video ID (e.g. 'dQw4w9WgXcQ')
    :param languages: List of preferred languages
    :return: subtitles as plain text
    """
    try:
        lectures=fetch_lecture_name_and_video_ids()
        lecture_dict={vid: name for name, vid in lectures}
        ytt_api = YouTubeTranscriptApi()
        for k, v in lecture_dict.items():
            print(f"Fetching subtitles for lecture: {v}")
            transcript= ytt_api.fetch(k)
            with open(f"{v}.txt", "w", encoding="utf-8") as f:
                for snippet in transcript:
                    f.writelines('\n' + snippet.text + '\n')

    except Exception as e:
        return f"Error fetching subtitles: {e}"



get_youtube_subtitles()        