# from flask import Flask, request, jsonify
# from app.agent_call.external import format_github_request,text_composer
# import threading
# import time
# import requests
# import psycopg
# from flask import jsonify,request,current_app
# from app.agent_call import bp
# from datetime import datetime,timedelta
# from langgraph.types import Command
# import pandas as pd
# from app.models import User,Post
# from app import db
# from app.agent_call.external import doy_to_date
# from app.extensions import graph_context
# from app.agent_call.graph import builder
# from langgraph.checkpoint.postgres import PostgresSaver
# import psycopg
# from app.extensions import pool
# import logging
# logging.basicConfig(level=logging.INFO)
# # from app.agent_call.graph import graph
# # Start listener thread when app launches
# # listener_thread = threading.Thread(target=background_listener, args=(graph,), daemon=True)
# # listener_thread.start()
# from redis import Redis
# import rq

# @bp.route("/health",methods=['GET'])
# def health_check():
#     print('Checking Health Status')
#     return jsonify(status="ok")




# # this is like a request sent to this api from another app, like  push event to enable it to do something

# # @bp.route("/agent", methods=["POST"])
# # def run_agent():
# #     from app.tasks import extract_commits
# #     event = request.headers.get("X-GitHub-Event")
# #     if event != "push":
# #         return jsonify({"msg": "Not a push event"}), 200
# #     data = request.json
# #     username = data["repository"]["full_name"].split('/')[0]
# #     user = User.query.filter_by(username=username).first_or_404()
# #     # extract_commits(data) function to perform
# #     # db.session.commit()
# #     return 'Agent run'
    

