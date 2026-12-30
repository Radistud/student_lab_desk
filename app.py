import dearpygui.dearpygui as dpg
dpg.create_context()

experiments = 5
values = ['k', 'p', 'g']


with dpg.window(label="Data", tag="data", width=500, height=600):
    with dpg.table(header_row=True, row_background=True, borders_innerH=True, borders_outerH=True, borders_innerV=True, borders_outerV=True):
        for ex in range(experiments + 1):
            label = str(ex or 'Num')
            dpg.add_table_column(label=label)

        for va in values:
            with dpg.table_row():
                for ex in range(experiments + 1):
                    if ex == 0:
                        dpg.add_text(va)
                    else:
                        dpg.add_input_float(step=0)



with dpg.window(tag="primary"):
    dpg.add_text('Some very long line')


dpg.create_viewport(title='Test')
dpg.setup_dearpygui()
dpg.show_viewport()
dpg.set_primary_window("primary", True)
dpg.start_dearpygui()
dpg.destroy_context()
