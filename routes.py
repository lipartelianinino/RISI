import os

from flask import render_template, session, redirect, url_for
from forms import SignInForm, RestaurantForm, CommentForm, LoginForm
from ext import app, db
from models import Restaurant, Comment, User
from flask_login import login_user, logout_user, login_required


@app.before_request
def set_default_role():
    session["role"] = "Guest"

@app.route("/")
def home():
    return render_template("main.html")


@app.route("/aboutus")
def aboutus():
    return render_template("aboutus.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter(User.username == form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            return redirect(url_for("home"))


    return render_template("login.html", form=form)

@app.route("/signin", methods=["GET", "POST"])
def signin():
    form = SignInForm()
    if form.validate_on_submit():
        new_user = User(username=form.username.data, password=form.password.data)

        db.session.add(new_user)
        db.session.commit()

        return redirect(url_for("login"))

    return render_template("signin.html", form=form)

@app.route("/logout")
def logout():
    logout_user()

    return redirect(url_for("home"))

@app.route("/browse")
def browse():
    restaurants = Restaurant.query.all()
    return render_template("browse.html", role=session.get("role"), restaurants=restaurants)


from forms import CommentForm


@app.route("/detailed/<int:id>", methods=["GET", "POST"])
def detailed(id):
    restaurant = Restaurant.query.get_or_404(id)
    comments = Comment.query.filter(Comment.restaurant_id == restaurant.id).all()

    form = CommentForm()

    if form.validate_on_submit():
        new_comment = Comment(text=form.comment.data,  restaurant_id=restaurant.id)
        db.session.add(new_comment)
        db.session.commit()
        return redirect(url_for('detailed', id=restaurant.id))

    return render_template("detailed.html",restaurant=restaurant,comments=comments,form=form)


@app.route('/create', methods=["GET", "POST"])
@login_required
def create_restaurant():
    restaurant_form = RestaurantForm()

    if restaurant_form.validate_on_submit():
        image = restaurant_form.img.data
        img_folder = os.path.join(app.root_path, "static", "img")
        os.makedirs(img_folder, exist_ok=True)

        if image:
            filename = image.filename
            img_location = os.path.join(img_folder, filename)
            image.save(img_location)
        else:
            filename = "default.jpg"

        new_restaurant = Restaurant(
            name=restaurant_form.name.data,
            address=restaurant_form.address.data,
            img=filename
        )

        db.session.add(new_restaurant)
        db.session.commit()

        return redirect(url_for('browse'))

    return render_template("create.html", form=restaurant_form)


@app.route('/delete/<int:restaurant_id>', methods=['POST'])
def delete_restaurant(restaurant_id):
    restaurant = Restaurant.query.get_or_404(restaurant_id)

    if restaurant.img != "default.jpg":
        img_path = os.path.join(app.root_path, 'static', 'img', restaurant.img)
        if os.path.exists(img_path):
            os.remove(img_path)

    db.session.delete(restaurant)
    db.session.commit()

    return redirect(url_for('browse'))



