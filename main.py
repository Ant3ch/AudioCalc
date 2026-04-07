from MenuBuilder import create_menu_from_dict, MenuManager
from fourier_math import (
    serie_fourier, serie_fourier_complete, serie_shift,
    fourier_transform, fourier_transform_complete,
    dirac_impulse, dirac_impulse_complete,
    tf_linearity, tf_shift, tf_modulation,
    tf_convolution, tf_parseval,
    filter_types, time_freq_duality,
    signal_analysis_steps, spectrum_interpretation,
    exercise_1_help, exercise_2_help, exercise_3_help,
    hz_to_period, period_to_hz, bandwidth, nyquist_freq
)


manager = create_menu_from_dict({
    "SERIE FOURIER": {
        "Rapide": serie_fourier,
        "Complet": serie_fourier_complete,
        "Decalage": serie_shift,
        "Ex 1": exercise_1_help,
        "Ex 2": exercise_2_help,
    },
    "TF & TFI": {
        "Rapide": fourier_transform,
        "Complet": fourier_transform_complete,
        "Dirac": {
            "Rapide": dirac_impulse,
            "Complet": dirac_impulse_complete,
        },
        "Proprietes": {
            "Linearite": tf_linearity,
            "Retard": tf_shift,
            "Modulat": tf_modulation,
            "Convol": tf_convolution,
            "Parseval": tf_parseval,
        }
    },
    "FILTRAGE": {
        "Types": filter_types,
        "T<->F": time_freq_duality,
        "Analyse": signal_analysis_steps,
        "Spectre": spectrum_interpretation,
    },
    "OUTILS": {
        "Convert": {
            "Hz<->T": hz_to_period,
            "T->Hz": period_to_hz,
        },
        "Calculs": {
            "Bande": bandwidth,
            "Nyquist": nyquist_freq,
        },
    },
})


def format_status(manager):
    """Format status: B:0|P:8|N:9|Pa:1/3"""
    parts = []

    if manager.can_go_back():
        parts.append("B:0")

    menu = manager.current_menu
    if menu.can_previous():
        parts.append("P:8")
    if menu.can_next():
        parts.append("N:9")

    parts.append("Pa:" + str(menu.current_page + 1) + "/" + str(menu.total_pages()))

    output = ""
    i = 0
    while i < len(parts):
        if i > 0:
            output = output + "|"
        output = output + parts[i]
        i = i + 1

    return output


def main():
    print("\n=== AUDIO VISUEL ===")
    print("Fourier Analysis")
    print("Calc Edition")

    while True:
        menu = manager.current_menu
        print("")
        menu.display()
        print(format_status(manager))

        choice = input("Choix: ").strip()

        if choice == "0" and manager.can_go_back():
            manager.go_back()

        elif choice == "8":
            menu.prev_page()

        elif choice == "9":
            menu.next_page()

        elif choice.isdigit():
            idx = int(choice) - 1
            opts = menu.get_page_options()

            if 0 <= idx < len(opts):
                opts[idx].execute()
            else:
                print("Choix invalide")

        else:
            print("Choix invalide")


main()
