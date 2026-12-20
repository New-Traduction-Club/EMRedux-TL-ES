# Traducción multilínea de poemas y notas
# Los objetos Poem del mod no tienen add_translation: se les pone el
# título y el texto en español directamente al activar el idioma.
translate spanish python:
    def _poema_es(_nombre, title=None, text=None):
        try:
            _obj = globals().get(_nombre)
            if _obj is None:
                return
            if "_poemas_originales" not in globals():
                globals()["_poemas_originales"] = {}
            if _nombre not in _poemas_originales:
                _poemas_originales[_nombre] = (getattr(_obj, "title", None), getattr(_obj, "text", None))
            if title is not None:
                _obj.title = title
            if text is not None:
                _obj.text = text
        except Exception:
            pass

    _poema_es("poem_nlist",
        text = """\
Beicon
Huevos
Harina
Azúcar extrafino
Nata montada
¿Chocolate?"""
    )

    _poema_es("poem_sayonote",
        title = "Querida Sayori,",
        text = """\
¡¡¡Bienvenida de nuevo al club de literatura!!!
Sabemos que las cosas no han sido fáciles,
pero queremos que sepas que cuentas
con todas nosotras.

Un abrazo,
Monika,  {font=mod_assets/gui/font/yuri.ttf}{size=+12}Yuri,{/size}{/font}"""
    )

    _poema_es("poem_theshimmer",
        title = "El brillo",
        text = """\
Nunca tuve un motivo
para mirar tras mi puerta.
Tenía comida, agua y cama.
¿Qué más me hacía falta?

Mi habitación está en completa oscuridad,
pero estoy a gusto, más o menos.
Mis ojos se acostumbraron
a ver solo lo que quería.

Un tiempo después me desperté
y vi luz bajo la puerta.
Me quemaba los ojos, aparté la vista,
pero ahí seguía, ¡qué fastidio!

Al rato volví a mirar
y ya no quemaba tanto.
Era una luz cálida, acogedora,
que me invitaba a descubrir más.

Al principio dije que no.
'¿Para qué perder el tiempo?
¿Para qué, si con esto
me basta por ahora?'

Pero la luz calentaba el suelo
y me entró envidia:
mi habitación, cuando duermo,
se enfría mucho.

Al final cedo y abro.
La puerta se abre sin ruido
y me inundan luces que queman y colores
que nunca había visto.

Fuera hay un pasillo
que no se acaba nunca,
puertas como la mía, abiertas y cerradas,
luces brillantes, apagadas, parpadeando.

La de enfrente está abierta,
llena de colores preciosos:
azules, verdes, morados y rosas,
como nunca había visto.

Dentro había tarros vacíos.
Cogí uno para mí
y guardé un poco de color,
rosa y blanco, brillando con fuerza.

Ahora mi puerta está medio cerrada,
porque a veces me gustan
las sombras, la oscuridad
y el silencio que traen.

Pero cuando duermo y hace frío,
la luz rosa cruza mi habitación
y me enseña los colores que hay aquí dentro
que me estaba perdiendo

Todo este tiempo"""
    )

    _poema_es("poem_dollhouse",
        title = "Casita de muñecas",
        text = """\
Recuerdo mis juguetes
de cuando era pequeña:
un gatito, un caballo, un peluche
y una casita de muñecas.

La casa era muy rara:
sus paredes se podían cerrar
y un hogar perfecto
para todas tus muñecas perfectas podías montar.

Podías tener una familia
viviendo en su interior,
un hogar perfecto y pequeño
de muñecas perfectas.

Pero cuando las guardas
y cierras las paredes,
¿seguirían como estaban,
muñequitas perfectas?

¿Se querrían?
¿Lo intentarían?
¿Gritarían?
¿Llorarían?

Tras sonrisas de plástico,
¿alguien notaría la diferencia?"""
    )

    _poema_es("poem_leavingnote",
        text = """\
{size=-8}[player], siento haber salido corriendo.

Pero hay algo importante que me está comiendo por dentro y no está bien que te lo oculte. Y como no tengo valor para decírtelo a la cara, te escribo esta nota.

Mi padre tiene tu dirección. Y la de Sayori.

¿Recuerdas aquella visita de hace un par de semanas? ¿La de hacer cupcakes para el festival? Pues tuve que pedirle permiso hasta para salir de casa. Y como quería saber exactamente qué iba a hacer... sí. Y con Sayori, hace unos meses fui a su casa por una tontería de fiesta de pijamas. Lo mismo.

No sé, supongo que pensé que las posibilidades de que atara cabos eran cero. Pero fue una puta estupidez por mi parte arriesgarme así, cuando te estaba poniendo en peligro a ti y quizá incluso a Sayori. No puedo justificarlo.

Pero cuando vi que podía irme con la familia de mamá, supe que tenía una salida, una forma de mantenerte lejos de su punto de mira. Tengo tu número de móvil. En cuanto esté fuera de la ciudad, por lo menos, y tenga forma de contactar contigo, te avisaré de que estoy bien. Pero si estás enfadado conmigo (con toda la razón) y no quieres saber nada de mí... lo entiendo.

Así que lo siento muchísimo, de verdad, por todo. Por arrastrarte a este lío, por tirar nuestra relación por la borda y, sobre todo, por poner tu vida en riesgo.

Te quiero de verdad, pero no puedo quedarme aquí.{/size}
"""
    )

    _poema_es("poem_breakinnote",
        text = """\
{size=+10}
NO VAYAS A MI CASA
VE DIRECTO AL AUTOCAR
- [player!u]
"""
    )

    _poema_es("poem_breakupnote",
        title = "{size=-8}[player]{/size}",
        text = """{size=-8}Ya sabes lo mal que se me da decirte las cosas a la cara, así que así están las cosas. Voy a ir al grano.

Necesitas ayuda de verdad. Por lo que me contó Sayori, en el club parecías un loco. Pensaron que ibas a hacerte daño, o a hacérmelo a mí, o a ellas. Algo va muy mal y necesitas ver a alguien, ya, ayer mismo.

No sé si lo provoqué yo o no. Me da mucho miedo haberlo hecho. Nunca quise hacerte daño, ni siquiera cuando tú me lo hiciste a mí, porque sé que no era tu intención. Pero no es algo que podamos arreglar. Somos lo peor el uno para el otro. Revelaste lo de mi maltrato a todas las personas que conozco y a las que quería ocultárselo. Probablemente te convertí en lo que vi hoy. Nunca podré perdonarte, ni perdonarme, así que quizá deberíamos dejarlo antes de que sea peor.

Seguramente debería decir la verdad por una vez y admitir que, a pesar de todo esto, sigo queriéndote. Todo esto es una mierda, lo sé. Estaba preocupada, así que vine a asegurarme de que seguías vivo y a decirte esto. Resulta que soy más cobarde de lo que pensaba, así que sí, te ha tocado una nota.

Estaré en casa de Sayori. Por favor, no vengas, por tu bien y por el mío.

Por favor, pide ayuda.{/size}
"""
    )

    _poema_es("poem_exitmusic",
        title = "Exit Music",
        text = """\

Ahí estábamos los dos,
en una habitación blanca,
con el sol por la ventana.
Daba igual el final,
daba igual el principio:
solo quería lo mejor para ti.

Tus manitas,
tu sonrisa de gata loca,
todo era perfecto,
aunque durara poco.
Pero todo se vino abajo
porque tuviste que irte.

Y ahora que ya no estás"""
    )

    _poema_es("poem_suicidenote",
        title = "{s}No puedo hacer{/s} {s}No puedo{/s} {s}Esta es la{/s}",
        text = """\
ojala te hubiera preguntado si creias en dios porque ahora mismo ojala creyera yo.

{s}Tu{/s} {s}Todavia{/s} {s}q{/s} Incluso despues de todo, no quiero que te pase nada. Por favor cuidate. {s}A Sayo{/s} {s}por favor{/s} Diles a mis amigas que las quiero.

Llevo un tiempo pensando en esto y es {s}la{/s} mi unica salida. Nunca voy a tener una vida normal, no despues de la mierda que he pasado.

Siempre estuve {s}sin po{/s} sin poder hacer nada. Sin poder parar a papa, sin poder escapar, sin poder {s}parar t{/s} tener mi vida para mi, y sin poder cambiar nada de verdad.

A veces tomar el control es lo ultimo que puedes hacer, y eso es lo que estoy haciendo. Por fin puedo elegir. Por eso.

Te quiero
Lo siento [player]
"""
    )

    _poema_es("poem_sayonote_lsp",
        title = "Querida Sayori,",
        text = """\
¡¡¡Bienvenida de nuevo al club de literatura!!!
Sabemos que las cosas no han sido fáciles,
pero queremos que sepas que cuentas
con todos nosotros.

Un abrazo,
Monika,  {font=mod_assets/gui/font/yuri.ttf}{size=+12}Yuri,{/size}{/font}  {font=gui/font/Halogen.ttf}{size=-8}[persistent.playername],{/size}{/font}  {font=gui/font/n1.ttf}{size=-16}Natsuki{/size}{/font}"""
    )

    _poema_es("poem_inlimbo2",
        text = """\
    Las cosas pueden cambiar.
    """
    )

    _poema_es("poem_inlimbo3",
        text = """\
    {s}Las cosas pueden cambiar.{/s}
    No pueden.
    """
    )

translate None python:
    try:
        for _nombre, (_titulo, _texto) in list(globals().get("_poemas_originales", {}).items()):
            _obj = globals().get(_nombre)
            if _obj is not None:
                _obj.title = _titulo
                _obj.text = _texto
    except Exception:
        pass
