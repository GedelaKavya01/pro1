from flask import Flask,request,render_template,redirect,url_for
app=Flask(__name__)
users={}
tasks={}
@app.route('/')
def home():
    return render_template('index.html')
@app.route('/register',methods=['GET','POST'])
def register():
     if request.method=='POST':
         uname=request.form['username']
         password=request.form['password']
         if uname not in users:
            users[uname]={'password':password}
            return redirect(url_for('login'))
         else:
            return 'account already existed'
     return render_template('register.html')  
@app.route('/login',methods=['GET','POST'])
def login():
     if request.method=='POST':
         login_uname=request.form['username']
         login_password=request.form['password']
         if login_uname in users:
             stored_password=users[login_uname]['password']
             if stored_password==login_password:
                 return redirect(url_for('dashboard',username=login_uname))
             else:
                 return 'password wrong'             
         else:
             return 'user not found'
     return render_template('login.html')
@app.route('/dashboard/<username>')
def dashboard(username):
    return render_template('dashboard.html',username=username)

@app.route('/create/<username>', methods=['GET', 'POST'])
def create(username):
    if request.method == 'POST':
        title = request.form.get('title')
        deadline = request.form.get('deadline')

        # Create a task list for the user if it doesn't exist
        if username not in tasks:
            tasks[username] = []

        # Add the task
        tasks[username].append({'title': title, 'deadline': deadline})

        # Redirect to display page
        return redirect(url_for('display', username=username))

    return render_template('create.html', username=username)


@app.route('/display/<username>')
def display(username):
    user_tasks = tasks.get(username, [])
    return render_template('display.html', username=username, tasks=user_tasks)

# UPDATE action
@app.route('/update/<username>/<int:task_index>', methods=['GET', 'POST'])
def update(username, task_index):
    user_tasks = tasks.get(username, [])
    if task_index < 0 or task_index >= len(user_tasks):
        return "Invalid task index"

    if request.method == 'POST':
        new_title = request.form['title']
        new_deadline = request.form['deadline']
        user_tasks[task_index]['title'] = new_title
        user_tasks[task_index]['deadline'] = new_deadline
        return redirect(url_for('display', username=username))

    task = user_tasks[task_index]
    return render_template('update.html', username=username, task=task, index=task_index)

#  delete

@app.route('/delete/<username>/<int:task_index>', methods=['POST'])
def delete(username, task_index):
    if username in tasks and 0 <= task_index < len(tasks[username]):
        tasks[username].pop(task_index)
    return redirect(url_for('display', username=username))

# logout 

@app.route('/logout')
def logout():
    return redirect(url_for('login'))
app.run(debug=True, use_reloader=True)