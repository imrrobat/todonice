from nicegui import ui
from snip import farsi_rtl, no_scroll

ui.add_head_html(no_scroll)
ui.add_head_html(farsi_rtl)

ui.dark_mode(True)
tasks = []

def add_task():
    tasks.append(str(new_task.value))
    new_task.value = ''
    task_view.refresh()

def done_task(task):
    tasks.remove(task)
    task_view.refresh()
    
with ui.column().classes('items-center justify-center w-full h-screen gap-8'):
    with ui.row().classes('gap-1'):
        new_task = ui.input('کار جدید وارد کنید')\
                   .props('outlined dense input-class="text-right"')\
                   .style('font-size:28px; font-weight:bold;')
        ui.button(icon='add', on_click=add_task)\
                               .classes('h-10 w-10')\
                               .props('unelevated dense color=red-8')
    with ui.column():
        @ui.refreshable
        def task_view():
            if tasks:
                with ui.scroll_area().style('border:1px solid;width:67vh;'):
                    for task in tasks:
                        with ui.row().classes('w-full items-center justify-center'):
                            ui.label(task).style('font-size:28px; font-weight:bold;')
                            ui.button(icon='done', on_click=lambda t=task:done_task(t)).props('dense unelevated color=green-5')
                        ui.separator()
            else:
                ui.label('کاری برای انجام نیست!').style('font-size:28px; font-weight:bold;')
        task_view()

ui.run(title='SimpleToDo',host='0.0.0.0', port=8080)
