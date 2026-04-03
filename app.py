from flask import Flask, request, jsonify
from flask_cors import CORS
import instaloader

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return "Instagram Downloader API Running 🚀"

@app.route('/download', methods=['POST'])
def download():
    data = request.get_json()
    url = data.get("url")

    try:
        loader = instaloader.Instaloader()

        # Extract shortcode from URL
        shortcode = url.strip("/").split("/")[-1]

        post = instaloader.Post.from_shortcode(loader.context, shortcode)

        video_url = post.video_url if post.is_video else post.url

        return jsonify({
            "status": "success",
            "download_url": video_url
        })

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        })

if __name__ == "__main__":
    app.run(debug=True)