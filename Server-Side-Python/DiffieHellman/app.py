from flask import Flask, render_template, request

app = Flask(__name__)

# Modular exponentiation
def mod_exp(base, exp, mod):
    result = 1
    base = base % mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        exp = exp // 2
        base = (base * base) % mod
    return result

@app.route("/", methods=["GET", "POST"])
def index():
    p = g = a = b = ""
    result = {}
    message = ""
    
    if request.method == "POST":
        p = request.form.get("p", "").strip()
        g = request.form.get("g", "").strip()
        a = request.form.get("a", "").strip()
        b = request.form.get("b", "").strip()
        
        if not p or not g or not a or not b:
            message = "⚠ Please enter all values"
        else:
            try:
                p = int(p)
                g = int(g)
                a = int(a)
                b = int(b)
                
                # Public keys
                A = mod_exp(g, a, p)
                B = mod_exp(g, b, p)
                
                # Shared keys
                key1 = mod_exp(B, a, p)
                key2 = mod_exp(A, b, p)
                
                result = {
                    "A": A,
                    "B": B,
                    "key1": key1,
                    "key2": key2
                }
            except:
                message = "⚠ Invalid input (use numbers only)"
                
    return render_template(
        "index.html",
        p=p, g=g, a=a, b=b,
        result=result,
        message=message
    )

if __name__ == "__main__":
    app.run(debug=True, port=5001)
