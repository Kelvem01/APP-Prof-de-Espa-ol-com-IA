from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import login_required, current_user
from app import db

bp = Blueprint('profile', __name__, url_prefix='/profile')


@bp.route('/', methods=['GET', 'POST'])
@login_required
def profile():
    if request.method == 'POST':
        action = request.form.get('action', '')

        if action == 'level':
            new_level = request.form.get('level', '')
            if new_level in ('iniciante', 'intermediario', 'avancado'):
                current_user.level = new_level
                db.session.commit()
                flash('Nível atualizado com sucesso!', 'success')
            else:
                flash('Nível inválido.', 'danger')

        elif action == 'password':
            current_pw = request.form.get('current_password', '')
            new_pw = request.form.get('new_password', '')
            confirm_pw = request.form.get('confirm_password', '')

            if not current_user.check_password(current_pw):
                flash('Senha atual incorreta.', 'danger')
            elif len(new_pw) < 6:
                flash('A nova senha deve ter pelo menos 6 caracteres.', 'danger')
            elif new_pw != confirm_pw:
                flash('As novas senhas não conferem.', 'danger')
            else:
                current_user.set_password(new_pw)
                db.session.commit()
                flash('Senha alterada com sucesso!', 'success')

        return redirect(url_for('profile.profile'))

    return render_template('profile.html')
