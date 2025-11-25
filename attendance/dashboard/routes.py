from flask import Blueprint, render_template, request, redirect, url_for, jsonify, flash
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
import os
from attendance.models import db, Store_list, Employee_List, Attendance_logs, Employee_reports
from datetime import datetime



dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/")
@dashboard_bp.route("/store_add",methods=["GET","POST"])
@login_required
def store_add():
    if request.method=="POST":
        store=Store_list(
        store_id=(request.form.get("store_id") or "").strip(),
        store_name=request.form.get("store_name"),
        email=request.form.get("email"),
        address=request.form.get("address"),
        contact=request.form.get("contact"),
        created_on=datetime.utcnow(),

        )
        db.session.add(store)
        db.session.commit()
        flash("Store added successfully!", "success")
        return redirect(url_for("dashboard.store_list"))
    return render_template("dashboard/store_add.html")
@dashboard_bp.route("/store_list", methods=["GET"])
@login_required
def store_list():
    store=Store_list.query.all()
    store=[{
        "store_id":store.store_id,
        "store_name":store.store_name,
        "email":store.email,
        "store_address":store.address,
        "contact":store.contact,
        "created_on":store.created_on,

    }for store in store]
    return render_template("dashboard/store_list.html",store=store)


@dashboard_bp.route("/employee_add",methods=["GET","POST"])
@login_required
def employee_add():
    if request.method=="POST":
        employee=Employee_List(
        store_id=request.form.get("store_id"),
        store_name=request.form.get("store_name"),
        employee_id = request.form.get("employee_id"),
        employee_name = request.form.get("employee_name"),
        email=request.form.get("email"),
        role=request.form.get("role"),
        contact=request.form.get("contact"),
        hourly_rate=float(request.form.get("hourly_rate")),
        created_on=datetime.utcnow()
        )
        db.session.add(employee)
        db.session.commit()
        flash("Employee added successfully!", "success")
        return redirect(url_for("dashboard.employee_profiles"))
    return render_template("dashboard/employee_add.html")


@dashboard_bp.route("/employee_profiles", methods=["GET"])
@login_required
def employee_profiles():
    employees = [{
        "store_id": e.store_id,
        "store_name": e.store_name,
        "employee_id": e.employee_id,
        "employee_name": e.employee_name,
        "email": e.email,
        "role": e.role,
        "contact": e.contact,
        "hourly_rate": e.hourly_rate,
        "created_on": e.created_on
    } for e in Employee_List.query.all()]
    return render_template("dashboard/employee_profiles.html", employees=employees)

@dashboard_bp.route("/attendance_logs",methods=["GET","POST"])
@login_required
def attendance_logs():
    if request.method=="POST":
        employee_id=request.form.get("employee_id")
        employee_name=request.form.get("employee_name")
        store_name=request.form.get("store_name")
        check_in = datetime.strptime(request.form.get("check_in"), "%Y-%m-%d %H:%M")
        check_out = datetime.strptime(request.form.get("check_out"), "%Y-%m-%d %H:%M")
        worked_hours = (check_out - check_in).seconds / 3600
        notes=request.form.get("notes")

        attendance=Attendance_logs(
            employee_id=employee_id,
            employee_name=employee_name,
            store_name=store_name,
            check_in=check_in,
            check_out=check_out,
            worked_hours=worked_hours,
            notes=notes
        )
        db.session.add(attendance)
        db.session.commit()
        flash("Attendance logged successfully!", "success")
        return redirect(url_for("dashboard.attendance_logs"))
    
    attendance=Attendance_logs.query.all()
    attendance=[{
        "employee_id":attendance.employee_id,
        "employee_name":attendance.employee_name,
        "store_name":attendance.store_name,
        "check_in":attendance.cehck_in,
        "check_out":attendance.check_out,
        "worked_hours":attendance.worked_hours,
        "notes":attendance.notes

    }for attendance in attendance]
    return render_template("dashboard/attendance_logs.html",attendance=attendance)

@dashboard_bp.route("/employee_reports",methods=["GET","POST"])
def employee_reports():
    if request.method=="POST":
        employee_name=request.form.get("employee_name")
        store_name=request.form.get("store_name")
        from_date=request.form.get("from_date")
        to_date=request.form.get("to_date")
        worked_hours = float(request.form.get("worked_hours"))
        hourly_rate = float(request.form.get("hourly_rate"))
        calculated_amount = worked_hours * hourly_rate

        report=Employee_reports(
            employee_name=employee_name,
            store_name=store_name,
            from_date=from_date,
            to_date=to_date,
            worked_hours=worked_hours,
            calculated_amount=calculated_amount,
            generated_on=datetime.utcnow()
        )

        db.session.add(report)
        db.session.commit()
        flash("Report generated successfully!", "success")
        return redirect(url_for("dashboard.employee_reports"))
    
    report=Employee_reports.query.all()
    report=[{
        "id":report.id,
        "employee_name":report.employee_name,
        "store_name":report.store_name,
        "from_date":report.from_date,
        "to_date":report.to_date,
        "worked_hours":report.worked_hours,
        "calculated_amount":report.calculated_amount,
        "generated_on":report.genrated_on

    }for report in report]
    return render_template("dashboard/employee_reports.html",report=report)

    
@dashboard_bp.route("/employee_profile/<int:eid>/delete", methods=["POST"])
def delete_employee(eid):
    employee = Employee_List.query.get(eid)
    if not employee:
        return jsonify(success=False, message="employee not found"), 404
    db.session.delete(employee)
    db.session.commit()
    return jsonify(success=True)

@dashboard_bp.route("/store_list/<int:sid>/delete", methods=["POST"])
def delete_store_list(sid):
    store = Store_list.query.get(sid)
    if not store:
        return jsonify(success=False, message="store not found"), 404
    db.session.delete(store)
    db.session.commit()
    return jsonify(success=True)