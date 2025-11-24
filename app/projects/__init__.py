from flask import Blueprint, render_template

projects_bp = Blueprint('projects', __name__, template_folder='templates')

@projects_bp.route('/projects')
def index():
    # 1. 这里是你的模拟数据库
    # 以后我们可以从真正的数据库读取这些数据
    my_projects = [
        {
            "name": "Simple Blog Platform",
            "url": "https://github.com/example/blog",
            "desc": "A lightweight blogging platform built with Flask."
        },
        {
            "name": "Task Manager App",
            "url": "#",  # 暂时用 # 占位
            "desc": "A web application to manage daily tasks and to-dos."
        },
        {
            "name": "Portfolio Website",
            "url": "#",
            "desc": "A personal portfolio to showcase my work and skills."
        },
        {
            "name": "Weather App", 
            "url": "#",
            "desc": "Fetch weather data from API."
        }
    ]

    # 2. 把数据通过变量传给模板
    # projects=my_projects 意思是：在模板里用 'projects' 这个名字来代表 my_projects 列表
    return render_template('projects.html', projects=my_projects)