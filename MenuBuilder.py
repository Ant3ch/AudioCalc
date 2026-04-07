"""
Menu Builder for small screens (calculators)
MicroPython compatible
"""

class MenuItem:
    def __init__(self, name, func):
        self.name = name
        self.func = func

    def execute(self):
        self.func()


class Menu:
    def __init__(self, options=None, page_size=3):
        self.options = options if options else []
        self.page_size = page_size
        self.current_page = 0

    def add_option(self, option):
        self.options.append(option)

    def total_pages(self):
        return (len(self.options) - 1) // self.page_size + 1 if self.options else 1

    def get_page_options(self):
        start = self.current_page * self.page_size
        end = start + self.page_size
        return self.options[start:end]

    def next_page(self):
        if self.current_page < self.total_pages() - 1:
            self.current_page += 1

    def prev_page(self):
        if self.current_page > 0:
            self.current_page -= 1

    def display(self):
        opts = self.get_page_options()
        i = 0
        while i < len(opts):
            opt = opts[i]
            name = opt.name
            if len(name) > 16:
                name = name[:13] + "..."
            print(str(i + 1) + ". " + name)
            i = i + 1

    def can_previous(self):
        return self.current_page > 0

    def can_next(self):
        return self.current_page < self.total_pages() - 1


class MenuManager:
    def __init__(self):
        self.menus = {}
        self.history = []
        self.current_menu = None

    def add_menu(self, name, menu):
        self.menus[name] = menu

    def set_start_menu(self, name):
        if name in self.menus:
            self.current_menu = self.menus[name]
            self.history = [self.current_menu]
        else:
            raise ValueError("Menu not found: " + name)

    def switch_menu(self, name):
        if name in self.menus:
            self.history.append(self.menus[name])
            self.current_menu = self.menus[name]

    def go_back(self):
        if len(self.history) > 1:
            self.history.pop()
            self.current_menu = self.history[-1]

    def can_go_back(self):
        return len(self.history) > 1


def create_menu_from_dict(items_dict, page_size=3):
    """Create menu from nested dict structure"""
    has_submenus = False
    for v in items_dict.values():
        if isinstance(v, dict):
            has_submenus = True
            break

    if not has_submenus:
        menu = Menu(page_size=page_size)
        for item_name, func in items_dict.items():
            menu.add_option(MenuItem(item_name, func))
        return menu

    manager = MenuManager()
    menus_to_add = [("main", items_dict)]
    processed = []

    while len(menus_to_add) > 0:
        menu_name, menu_dict = menus_to_add.pop(0)

        if menu_name in processed:
            continue
        processed.append(menu_name)

        menu = Menu(page_size=page_size)

        for item_name, item_value in menu_dict.items():
            if isinstance(item_value, dict):
                submenu_name = item_name.lower().replace(" ", "_")
                def switch_func(name=submenu_name):
                    manager.switch_menu(name)
                menu.add_option(MenuItem(item_name, switch_func))
                menus_to_add.append((submenu_name, item_value))
            elif item_value is not None:
                menu.add_option(MenuItem(item_name, item_value))

        manager.add_menu(menu_name, menu)

    manager.set_start_menu("main")
    return manager
