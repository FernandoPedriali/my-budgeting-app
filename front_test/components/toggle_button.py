from nicegui import ui


def base_toggle_button(options: dict, initial_value: str = None):  # type: ignore
    toggle_button = (
        ui.toggle(options, value=initial_value).props("stretch spread").classes("text-sm")
    )
    return toggle_button


def color_toggle(options_config: dict, initial_value: str = None):  # type: ignore
    """
    Cria um ui.toggle customizado a partir de um dicionário de configuração.

    :param options_config: Dicionário de configuração no formato:
        {
            'internal_value': {
                'display_name': 'Texto a Exibir',
                'color': 'cor-do-quasar'
            },
            ...
        }
    :param initial_value: O 'internal_value' (ex: 'expense') que
                          deve ser selecionado no início.
    """

    # Dicionário para as opções do toggle: {'expense': 'Despesa', 'income': 'Receita'}
    toggle_options = {value: config["display_name"] for value, config in options_config.items()}

    # Dicionário para o mapa de cores: {'expense': 'negative', 'income': 'positive'}
    color_map = {value: config["color"] for value, config in options_config.items()}

    # Criar o Toggle
    toggle = base_toggle_button(toggle_options, initial_value=initial_value)

    # Definir a cor inicial
    toggle.props(f"toggle-color={color_map.get(initial_value, 'primary')}")

    # Criar a função de alterar cor
    def update_color(e):
        # e.value agora será 'expense', 'income', etc.
        new_color = color_map.get(e.value, "primary")
        toggle.props(f"toggle-color={new_color}")

    # Chamar função de alterar cor ao alterar valor
    toggle.on_value_change(update_color)

    # Retornar o componente
    return toggle
