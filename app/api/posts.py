from flask import jsonify,request,url_for,current_app
from app.models import Post,User
from app.api import bp
from app.api.errors import bad_request
from app import db
import pandas as pd
from app.agent_call.external import doy_to_date
import time
from app.api.auth import token_auth
import json
from app.posting.linkedin_post import post_linkedin
from app.posting.twitter_post import post_thread
# @bp.route('/posts/<thread_id>/<date>', methods=['POST'])
# def create_posts(thread_id,date):
#     username = 'rashadmin'
#     user_id = User.query.filter_by(username=username).first_or_404().id
#     if user_id is None:
#         return bad_request('User does not exist')
#     post = Post()
#     post.from_dict(info)
#     db.session.add(post)
#     db.session.commit()
#     response = jsonify(post.to_dict())
#     response.status_code = 201
#     response.headers['Location'] = url_for('api.get_post', id=post.id)
#     return response


# @bp.route('/posts/<id>', methods=['GET'])
# def get_post(id):
#     return jsonify(Post.query.get_or_404(id).to_dict())

# @bp.route('/posts', methods=['GET'])
# def get_posts():
#     page = request.args.get('page', 1, type=int)
#     per_page = min(request.args.get('per_page', 10, type=int), 100)
#     data = Post.to_collection_dict(Post.query, page, per_page,
#                                    'api.get_posts')
#     return jsonify(data)

# @bp.route('/posts/<id>', methods=['PUT'])
# @token_auth.login_required
# def update_post(id):
#     post = Post.query.get_or_404(id)
#     data = request.get_json() or {}
#     post.from_dict(data)
#     db.session.commit()
#     return jsonify(post.to_dict())

