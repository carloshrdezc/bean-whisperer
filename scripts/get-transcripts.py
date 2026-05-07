from youtube_transcript_api import YouTubeTranscriptApi
import json

api = YouTubeTranscriptApi()

# James Hoffman Whiteboard Series playlist
# Playlist ID: PL0BqZlXENXW9Wh0fODrhGz7VgK4Ir22wC
# Let's try to get transcript for known videos

test_videos = [
    "xyGYYXIwaxc",  
    "zH7SrKzUQbA",
    "aIIxjDIJQhM",  # James Hoffman - How to Dial in Espresso
]

results = {}
for vid in test_videos:
    print(f"Trying video: {vid}")
    try:
        t = api.fetch(vid, languages=["en"])
        lines = [entry["text"] for entry in t]
        results[vid] = "\n".join(lines)
        print(f"  Got {len(lines)} lines, {len(results[vid])} chars")
    except Exception as e:
        print(f"  Error: {e}")

# Save results
with open("C:/Users/hernajic/.openclaw/workspace/skills/bean-whisperer/references/whiteboard-transcripts.json", "w") as f:
    json.dump(results, f, indent=2)
print("Saved to whiteboard-transcripts.json")
