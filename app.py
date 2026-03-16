from flask import Flask,render_template,request

app=Flask(__name__)

def check_password(password):
    score=0

    if len(password)>=8:
        score+=1
    if any(c.isupper() for c in password):
        score +=1
    if any(c.islower() for c in password):
        score +=1
    if any(c.isdigit() for c in password):
        score +=1
    if any (c in "!@#$%^&*()" for c in password):
        score +=1
    if score<=2:
        strength = "WEAK PASSWORD🚨"
    elif score<=4:
        strength = "AVERAGE ⚠️"
    elif score<=5:
        strength = "STRONG 💪"
    
    return strength,score

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/result',methods=['POST'])
def result():
    password=request.form['password']
    strength,score=check_password(password)
    return render_template('result.html',password=password,strength=strength,score=score)

app.run(debug=True)




