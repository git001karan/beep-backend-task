"""GET /jobs?city=Pune&q=analyst[&fresher_only=false] -> JSON, newest first."""
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load()


@app.get("/jobs")
def jobs():
    fresher_only = request.args.get("fresher_only", "true").lower() not in ("false", "0", "no")
    results = search(JOBS, city=request.args.get("city"), role_contains=request.args.get("q"),
                     fresher_only=fresher_only)
    resp = jsonify({"count": len(results), "jobs": results})
    resp.headers["Access-Control-Allow-Origin"] = "*"
    return resp


@app.get("/")
def index():
    return jsonify({"endpoints": ["GET /jobs?city=Pune&q=analyst"]})


if __name__ == "__main__":
    app.run(debug=False)
