from flask import Flask, render_template, request, jsonify, Response
from flask_cors import CORS
from openai import OpenAI
import os
from dotenv import load_dotenv
import time
import matplotlib
import matplotlib.pyplot as plt
import yfinance as yf
import pandas as pd 
import io

#remove graph type to just line

# change date format - yyyy-mm-dd 
# create different price options? USD? 

load_dotenv()

app = Flask(__name__)
CORS(app)

matplotlib.use('Agg')

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/info")
def info():
    return render_template("info.html")

@app.route("/graph")
def graph():
    return render_template("graph.html", cache_buster=int(time.time()))

@app.route("/test_key")
def test_key():
    return f"Key loaded: {os.getenv('OPENROUTER_API_KEY')[:10]}..."  

@app.route("/get_response", methods=["POST"])
def get_response():
    try:
        data = request.get_json(force=True)
        ticker = data.get("ticker") or "AAPL"
        price_type = data.get("price_type", "close")
        graph_type = data.get("graph_type", "line")
        start_date = data.get("start_date", "N/A")
        end_date = data.get("end_date", "N/A")

        prompt = f"Provide a short, professional summary of {ticker.upper()} stock performance and outlook from {start_date} to {end_date}. Keep it concise (Less then 50 words), factual, and avoid specific unverified price levels or patterns."

        completion = client.chat.completions.create(
            # new model
            model="xiaomi/mimo-v2-flash:free", 
            messages=[
                {"role": "system", "content": "You are a concise professional stock analyst."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300,
            temperature=0.7
        )

        ai_text = completion.choices[0].message.content.strip()
        return jsonify({"ai_response": ai_text})


    except Exception as e:
        print("Error:", e)
        return jsonify({"ai_response": "AI temporarily unavailable – try again in a few seconds."}), 500



    # except Exception as e:
    #     error_msg = f"API Error: {str(e)}"
    #     print("Full Error:", error_msg)
    #     import traceback
    #     traceback.print_exc()  
    #     return jsonify({"ai_response": error_msg}), 500

@app.route("/stock_chart.png")
def stock_chart():
    try:
        ticker = request.args.get("ticker", "AAPL").upper()
        start_date = request.args.get("start_date", "2025-01-01")
        end_date = request.args.get("end_date", "2026-01-01")
        df = yf.download(ticker, start=start_date, end=end_date, progress = False) #come back to later

        if df.empty:
            print("Error with data!")
            return "no data found for this ticker and its dates", 404
        fig, ax = plt.subplots(figsize=(9,4.5))
        ax.plot(df.index, df['Close'], label='Close Price', color = 'green') #linewidth increase / decrease ???
        ax.set_title(f"{ticker} Stock Price")
        ax.legend()
        ax.set_xlabel("Date")
        ax.set_ylabel("Price (USD)")
        ax.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()

        #save to memory, NOT A FILE
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=100)
        buf.seek(0)
        plt.close(fig)

        return Response(buf, mimetype="image/png")


    except Exception as e:
        print("Chart Error!", e) #console
        return "Sorry, couldn't create the chart", 500 #command line 


if __name__ == "__main__":
    app.run(debug=True, port=5001)