from flask import Flask, render_template_string
import requests
import os

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Таблица АПЛ 2025</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #0a0a23;
            color: #ffffff;
            text-align: center;
        }
        table {
            margin: 30px auto;
            border-collapse: collapse;
            width: 80%%;
            background-color: #1e1e3f;
            border-radius: 10px;
            overflow: hidden;
        }
        th, td {
            padding: 10px;
            border: 1px solid #444;
        }
        th {
            background-color: #28284e;
        }
        tr:nth-child(even) {
            background-color: #232345;
        }
        h1 {
            margin-top: 20px;
        }
    </style>
</head>
<body>
    <h1>Таблица Английской Премьер-Лиги (АПЛ)</h1>
    <table>
        <tr>
            <th>Место</th>
            <th>Команда</th>
            <th>Игры</th>
            <th>Победы</th>
            <th>Ничьи</th>
            <th>Поражения</th>
            <th>Очки</th>
        </tr>
        {% for team in table %}
        <tr>
            <td>{{ loop.index }}</td>
            <td>{{ team['team']['name'] }}</td>
            <td>{{ team['playedGames'] }}</td>
            <td>{{ team['won'] }}</td>
            <td>{{ team['draw'] }}</td>
            <td>{{ team['lost'] }}</td>
            <td>{{ team['points'] }}</td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
"""

@app.route('/')
def index():
    url = "https://api.football-data.org/v4/competitions/PL/standings"
    headers = {"X-Auth-Token": "e3deffed5f5840e9893c4f990711236e"}  # можно позже заменить на свой токен

    try:
        response = requests.get(url, headers=headers)
        data = response.json()
        table = data['standings'][0]['table']
    except Exception as e:
        print("Ошибка:", e)
        table = []

    return render_template_string(HTML_TEMPLATE, table=table)

if __name__ == '__main__':
    # Render задаёт порт через переменную среды
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
