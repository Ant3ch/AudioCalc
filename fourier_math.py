"""
Fourier Analysis - Educational content
MicroPython compatible
Optimized for small calculator screens
MAX 16 CHARS PER LINE
"""

def affiche(titre, lignes):
    """Display text with title on small screen"""
    print("\n--- " + titre + " ---")
    i = 0
    while i < len(lignes):
        print(lignes[i])
        i = i + 1
    input("[Entree]")


def serie_fourier():
    affiche("SERIE FOURIER", [
        "Signal : x(t)",
        "periode T",
        "",
        "x(t) = a0 +",
        " sum[an*cos(...)",
        "    + bn*sin(...)]",
        "",
        "Menu > Complet"
    ])


def serie_fourier_complete():
    affiche("SF FORMULA 1/4", [
        "Signal periodiq",
        "periode T",
        "",
        "x(t) = a0 +",
        " sum_{n=1}^inf",
        "[an*cos(nw0t)",
        " +bn*sin(nw0t)]"
    ])
    affiche("SF FORMULA 2/4", [
        "Coefficient a0:",
        "",
        "a0 = (1/T)",
        "  * INTEGR_0^T",
        "    x(t) dt"
    ])
    affiche("SF FORMULA 3/4", [
        "Coeff an, bn:",
        "",
        "an = (2/T)",
        " * INTEGR x*cos(nw0t)",
        "",
        "bn = (2/T)",
        " * INTEGR x*sin(nw0t)"
    ])
    affiche("SF formula 4/4", [
        "Forme exponentielle:",
        "",
        "x(t) = sum",
        "   [cn*e^(j*w0*t)]"
    ])

    affiche("SF FORMULA 5/5", [
        "Coefficients cn:",
        "",
        "cn = (1/T)",
        " * int_{-oo}^oo x*e^(-j*w0*t)dt",
        
      
    ])


def fourier_transform():
    affiche("TF / TFI", [
        "Signal x(t)",
        "",
        "TF:",
        "X(f)=int x*e^(...",
        "",
        "INVERSE:",
        "x(t)=intX*e^(...",
        "",
        "Menu > Complet"
    ])


def fourier_transform_complete():
    affiche("TF FORMULA 1/2", [
        "TRANSFORMEE:",
        "",
        "X(f) = INTEGR",
        "{-oo to +oo}",
        "x*e^(-j*2pi*f*t)",
        "dt"
    ])
    affiche("TF FORMULA 2/2", [
        "INVERSE TF:",
        "",
        "x(t) = INTEGR",
        "{-oo to +oo}",
        "X*e^(j*2pi*f*t)",
        "df"
    ])


def dirac_impulse():
    affiche("DIRAC: DEFINITION", [
        "delta(t) = ?",
        "",
        "1. Impulsion a t=0",
        "2. Largeur -> 0",
        "3. Hauteur -> infini",
        "4. Aire = 1",
        "",
        "Menu > Complet"
    ])


def dirac_impulse_complete():
    affiche("DIRAC PROP 1/3", [
        "Definition:",
        "",
        "delta(t) = 0 si t!=0",
        "",
        "INTEGR_{-oo}^oo",
        "delta(t) dt = 1"
    ])
    affiche("DIRAC PROP 2/3", [
        "Sifting Property:",
        "(crible)",
        "",
        "INTEGR_{-oo}^oo",
        "f(t)*delta(t-t0)",
        "dt = f(t0)",
        "",
        "Extrait signal a t0"
    ])
    affiche("DIRAC PROP 3/3", [
        "Transformee:",
        "",
        "TF[delta(t)]=1",
        "",
        "TF[delta(t-t0)]=",
        "e^(-j*2pi*f*t0)",
        "",
        "Decalage phase"
    ])


def tf_linearity():
    affiche("TF: LINEARITE", [
        "TF[a*x + b*y]",
        "= a*X(f) + b*Y(f)",
        "",
        "Important pour",
        "decomposition"
    ])


def serie_shift():
    affiche("DECALAGE 1/3", [
        "Change variable:",
        "",
        "Signal f(t)",
        "sur [-pi, pi]",
        "",
        "Domaine peut ne",
        "pas correspondre"
    ])
    affiche("DECALAGE 2/3", [
        "Solutions:",
        "",
        "Shift: g=f(t-t0)",
        "Decale par t0",
        "",
        "Scaling:",
        "g(t)=f(scale*t)"
    ])
    affiche("DECALAGE 3/3", [
        "Exercice:",
        "",
        "f(t) [-pi,pi]",
        "vers [-1,1]",
        "",
        "g(t)=f(k*t) ou",
        "g(t)=f(pi*t/L)",
        "Recalc an, bn"
    ])


def tf_shift():
    affiche("TF: RETARD", [
        "Signal decale:",
        "",
        "TF[x(t-t0)]",
        "= e^(-j*2pi*f",
        "  *t0) * X(f)",
        "",
        "Phase change"
    ])


def tf_modulation():
    affiche("TF: MODULATION", [
        "Mult exponential:",
        "",
        "TF[x(t)*exp",
        "(j*2pi*f0*t)]",
        "= X(f-f0)",
        "",
        "Decalage freq"
    ])


def tf_convolution():
    affiche("TF: CONVOLUTION", [
        "Temps <-> Freq:",
        "",
        "x*y (temps)",
        "<-> X*Y (freq)",
        "",
        "Filtrage=convol"
    ])


def tf_parseval():
    affiche("TF: PARSEVAL", [
        "Energie conserve:",
        "",
        "INTEGR |x|^2 dt",
        "= INTEGR |X|^2 df",
        "",
        "Energie = meme"
    ])


def filter_types():
    affiche("TYPES FILTRES", [
        "Passe-bas : f<fc",
        "",
        "Passe-haut : f>fc",
        "",
        "Passe-bande:",
        "f1 < f < f2"
    ])


def time_freq_duality():
    affiche("TEMPS<-> FREQ", [
        "Convolution T",
        "<-> Mult Freq",
        "",
        "Mult Temps",
        "<-> Convol Freq",
        "",
        "Court T",
        "= Large F"
    ])


def signal_analysis_steps():
    affiche("ANALYSE SIGNAL", [
        "1. Periode T",
        "   f0=1/T",
        "",
        "2. Ampli max/min",
        "",
        "3. Serie/TF",
        "",
        "4. Spectre"
    ])


def spectrum_interpretation():
    affiche("SPECTRE", [
        "f=0: DC (moyenne)",
        "",
        "f=f0: Fondamental",
        "",
        "f=n*f0: Harmo",
        "(n>1)",
        "",
        "Ampli = Energie"
    ])


def exercise_1_help():
    affiche("EX 1 - INDICES", [
        "Signal :",
        "x=s(t)+2*cos(...)",
        "",
        "Rejeter freq",
        "parasite f",
        "",
        "Filtre ideal"
    ])


def exercise_2_help():
    affiche("EX 2 - INDICES", [
        "Luminance :",
        "Image N/B",
        "",
        "Chercher :",
        "- Periode Tl",
        "- Freq fl",
        "- Harmoniques"
    ])


def exercise_3_help():
    affiche("EX 3 - INDICES", [
        "Porte : rect(t)",
        "",
        "TF = sinc",
        "sinc(pi*f*T)",
        "",
        "Largeur lobe",
        "= 1/T"
    ])


def hz_to_period():
    print("\n--- Hz to PERIODE ---")
    try:
        f = float(input("Freq(Hz): "))
        if f == 0:
            print("T = Infini")
        else:
            t = 1.0 / f
            print("T=" + str(round(t, 4)))
    except:
        print("Erreur entree")
    input("[Entree]")


def period_to_hz():
    print("\n--- PERIODE to Hz ---")
    try:
        t = float(input("Periode(s): "))
        if t == 0:
            print("f = Infini")
        else:
            f = 1.0 / t
            print("f=" + str(round(f, 2)))
    except:
        print("Erreur entree")
    input("[Entree]")


def bandwidth():
    print("\n--- BANDE PASSANTE ---")
    print("BW = f_max-f_min")
    try:
        f_min = float(input("f min: "))
        f_max = float(input("f max: "))
        bw = f_max - f_min
        print("BW=" + str(bw))
    except:
        print("Erreur entree")
    input("[Entree]")


def nyquist_freq():
    print("\n--- NYQUIST ---")
    print("f_Ny=2*f_signal")
    try:
        f_max = float(input("f max: "))
        f_ny = 2 * f_max
        print("f_Ny=" + str(f_ny))
    except:
        print("Erreur entree")
    input("[Entree]")
