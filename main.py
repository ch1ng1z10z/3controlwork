# main.py

import flet as ft
from db import main_db

def main(page: ft.Page):
    page.title = "Список покупок"
    page.theme_mode = ft.ThemeMode.LIGHT

    chil_list = ft.Column()
    input_field = ft.TextField(label="Введите товар", expand=True)

    def load_chils():
        chil_list.controls.clear()
        for chil_id, text in main_db.get_all_chils():
            chil_list.controls.append(create_chil_row(chil_id, text))
        page.update()

    def add_chil_click(e):
        if input_field.value.strip():
            new_id = main_db.add_chil(input_field.value.strip())
            chil_list.controls.append(create_chil_row(new_id, input_field.value.strip()))
            input_field.value = ""
            page.update()

    def create_chil_row(chil_id, text):
        chil_field = ft.TextField(value=text, read_only=True, expand=True)

        def enable_edit(e):
            chil_field.read_only = False
            page.update()

        def save_edit(e):
            main_db.update_chil(chil_id, chil_field.value)
            chil_field.read_only = True
            page.update()

        def delete_item(e):
            main_db.delete_chil(chil_id)
            load_chils()

        return ft.Row([
            chil_field,
            ft.IconButton(icon=ft.icons.EDIT, tooltip="Редактировать", on_click=enable_edit),
            ft.IconButton(icon=ft.icons.SAVE, tooltip="Сохранить", on_click=save_edit),
            ft.IconButton(icon=ft.icons.DELETE, icon_color="red", tooltip="Удалить", on_click=delete_item)
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

    page.add(
        ft.Row([input_field, ft.IconButton(icon=ft.icons.ADD, tooltip="Добавить", on_click=add_chil_click)]),
        chil_list
    )

    load_chils()

if __name__ == "__main__":
    main_db.init_db()
    ft.app(target=main)