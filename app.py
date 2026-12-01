from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="uk">
<head><meta charset="UTF-8"><title>Число Фібоначчі</title></head>
<body style="font-family: sans-serif; max-width: 500px; margin: 40px auto;">
    <h2>Обчислення n-го числа Фібоначчі</h2>
    <form method="get">
        <label>Введіть n (n ≥ 0): </label>
        <input type="number" name="n" value="{{ n }}" required>
        <button type="submit">Обчислити</button>
    </form>
    {% if result is not none %}
        <p style="color: green;"><b>Результат:</b> F({{ n }}) = {{ result }}</p>
    {% endif %}
    {% if error %}
        <p style="color: red;"><b>Помилка:</b> {{ error }}</p>
    {% endif %}
    <hr><small>Виконав: Моторін Максим Сергійович</small>
</body>
</html>
"""

def fibonacci(n: int) -> int:
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("Параметр n має бути цілим числом")
    if n < 0:
        raise ValueError("Параметр n не може бути від'ємним (n < 0)")
    if n == 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

@app.route("/", methods=["GET"])
def index():
    n_param = request.args.get("n")
    if n_param is None:
        return render_template_string(HTML_TEMPLATE, n=10, result=None, error=None), 200
    try:
        n = int(n_param)
        result = fibonacci(n)
        if request.args.get("format") == "json":
            return jsonify({"n": n, "fibonacci": result}), 200
        return render_template_string(HTML_TEMPLATE, n=n, result=result, error=None), 200
    except ValueError as e:
        if request.args.get("format") == "json":
            return jsonify({"error": str(e)}), 400
        return render_template_string(HTML_TEMPLATE, n=n_param, result=None, error=str(e)), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)