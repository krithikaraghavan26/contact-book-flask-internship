from flask import render_template, request, redirect, url_for, flash, session
from app.contacts import contacts_bp
from app.db import get_db
from app.utils import login_required

@contacts_bp.route("/")
@login_required
def list_contacts():
    conn = get_db()
    contacts = conn.execute(
        "SELECT id,name,phone,email FROM contacts WHERE user_id=?",
        (session["user_id"],)
    ).fetchall()
    conn.close()

    return render_template("contacts/list.html", contacts=contacts)

@contacts_bp.route("/add", methods=["GET", "POST"])
@login_required
def add_contact():
    if request.method == "POST":
        conn = get_db()
        conn.execute(
            "INSERT INTO contacts (name,phone,email,user_id) VALUES (?,?,?,?)",
            (request.form["name"], request.form["phone"],
             request.form["email"], session["user_id"])
        )
        conn.commit()
        conn.close()
        flash("Contact added")
        return redirect(url_for("contacts.list_contacts"))

    return render_template("contacts/add.html")

@contacts_bp.route("/edit/<int:id>", methods=["GET", "POST"])
@login_required
def edit_contact(id):
    conn = get_db()

    if request.method == "POST":
        conn.execute(
            "UPDATE contacts SET name=?,phone=?,email=? WHERE id=? AND user_id=?",
            (request.form["name"], request.form["phone"],
             request.form["email"], id, session["user_id"])
        )
        conn.commit()
        conn.close()
        flash("Updated successfully")
        return redirect(url_for("contacts.list_contacts"))

    contact = conn.execute(
        "SELECT id,name,phone,email FROM contacts WHERE id=? AND user_id=?",
        (id, session["user_id"])
    ).fetchone()
    conn.close()

    return render_template("contacts/edit.html", contact=contact)

@contacts_bp.route("/delete/<int:id>")
@login_required
def delete_contact(id):
    conn = get_db()
    conn.execute(
        "DELETE FROM contacts WHERE id=? AND user_id=?",
        (id, session["user_id"])
    )
    conn.commit()
    conn.close()
    flash("Contact deleted")
    return redirect(url_for("contacts.list_contacts"))