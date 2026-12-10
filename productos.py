BASE_IMAGENES = "https://res.cloudinary.com/mgqbdz81/image/upload/"

TALLAS_36_44 = ["36", "37", "38", "39", "40", "41", "42", "43", "44"]

FOTOS_KIT = {
    "Nike": (
        BASE_IMAGENES
        + "v1796791605/Caja_Nike_Air_Force_1_y_calcetines_oxunwe.png"
    ),
    "Adidas": (
        BASE_IMAGENES
        + "v1796791184/Caja_Adidas_y_calcetines_blancos_doblados_bbqqbw.png"
    ),
    "New Balance": (
        BASE_IMAGENES
        + "v1796792762/Caja_New_Balance_con_calcetines_blancos_gjigy5.png"
    ),
}

FOTO_KIT_AF1 = (
    BASE_IMAGENES
    + "v1796784112/Estuche_AF1_con_seis_placas_y_llavero_simip3.png"
)

KIT_AF1 = (
    "Caja Nike",
    "Un par de medias Nike",
    "Caja de accesorios",
    "Pines para la punta de los cordones",
    "Hebillas AF1 de diferentes colores",
    "Un par de cordones extra",
    "Protector antiarrugas",
)


def crear_producto(
    id,
    nombre,
    marca,
    precio,
    imagen,
    descripcion="",
    tallas=None,
    caracteristicas=(),
    video="",
    incluye=None,
    foto_accesorios=None,
):
    # None indica que el cliente consulta disponibilidad por WhatsApp.
    # Una lista vacía indica que el par está agotado.
    return {
        "id": id,
        "nombre": nombre,
        "marca": marca,
        "precio": precio,
        "imagen": BASE_IMAGENES + imagen,
        "video": video,
        "tallas": list(tallas) if tallas is not None else None,
        "incluye": list(incluye) if incluye is not None else [
            f"Caja {marca}",
            f"Un par de medias {marca}",
        ],
        "foto_accesorios": foto_accesorios or FOTOS_KIT[marca],
        "descripcion": descripcion,
        "caracteristicas": [
            {"titulo": titulo, "detalle": detalle}
            for titulo, detalle in caracteristicas
        ],
    }


productos = [
    # 1. Air Force 1 blanca clásica con el kit completo
    crear_producto(
        1,
        "Nike Air Force 1 '07",
        "Nike",
        "$200.000",
        "v1796540926/Air_Force_1_blanca_sobre_cemento_gris_ho4mhh.png",
        descripcion=(
            "Nike Air Force 1 calidad 1.1 importada. El clásico que nunca pasa "
            "de moda, disponible desde la talla 36 hasta la 44 europea. "
            "Suela gruesa y acabados de alta calidad."
        ),
        tallas=TALLAS_36_44,
        incluye=KIT_AF1,
        foto_accesorios=FOTO_KIT_AF1,
        caracteristicas=[
            (
                "Blanco de punta a talón",
                "La capellada, los cordones y la suela comparten el mismo blanco. "
                "El relieve del Swoosh y las costuras dibujan el perfil.",
            ),
            (
                "Puntera perforada",
                "Las hileras de perforaciones rompen la superficie lisa y le dan "
                "al frente ese acabado clásico de las AF1.",
            ),
            (
                "Silueta de cancha",
                "El corte bajo deja libre el tobillo y la suela gruesa le da peso "
                "visual al par, incluso debajo de un jean ancho.",
            ),
        ],
    ),

    # 2. Campus beige y negro
    crear_producto(
        2,
        "Adidas Campus 00 Beige-Negro",
        "Adidas",
        "$240.000",
        "v1796540557/Zapatilla_en_perfil_sobre_cemento_gris-3_hcqgaw.png",
        descripcion=(
            "Adidas Campus 00 en colorway beige y negro. Estilo retro de los 80s "
            "con materiales premium y suela de goma vulcanizada. "
            "Perfectas para el día a día."
        ),
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Beige con contraste negro",
                "Las tres franjas oscuras cortan el lateral beige y hacen que "
                "el diseño se lea desde lejos.",
            ),
            (
                "Textura de gamuza",
                "El acabado mate de la capellada le da profundidad al beige "
                "y destaca junto a los cordones gruesos.",
            ),
            (
                "Volumen dosmilero",
                "La lengüeta ancha y la punta redondeada quedan a la vista "
                "bajo la bota de un baggy jean.",
            ),
        ],
    ),

    # 3. Campus beige y verde
    crear_producto(
        3,
        "Adidas Campus 00 Beige-Verde",
        "Adidas",
        "$240.000",
        "v1796540557/Zapatilla_KickVault_sobre_cemento_gris-1_ibekee.png",
        descripcion=(
            "Adidas Campus 00 en colorway beige y verde. Un toque de color a tu "
            "outfit con la calidad y comodidad que caracteriza a Adidas."
        ),
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Franjas verde retro",
                "El verde resalta sobre el beige y le pone color al perfil "
                "sin quitarle protagonismo a la gamuza.",
            ),
            (
                "Cordones anchos",
                "La lazada gruesa llena el empeine y refuerza la silueta "
                "de skate de las Campus 00.",
            ),
            (
                "Tonos fáciles de combinar",
                "El beige recoge los tonos de un cargo arena y las franjas "
                "verdes contrastan con un denim azul oscuro.",
            ),
        ],
    ),

    # 4. Campus beige y blanco
    crear_producto(
        4,
        "Adidas Campus 00 Beige-Blanco",
        "Adidas",
        "$240.000",
        "v1796540320/Zapatilla_centrada_sobre_suelo_de_cemento_bj1djf.png",
        descripcion=(
            "Adidas Campus 00 en colorway beige y blanco. La combinación "
            "perfecta de elegancia y estilo urbano. Ideales para cualquier ocasión."
        ),
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Beige y blanco suave",
                "Las tres franjas blancas iluminan el lateral beige y dejan "
                "un contraste más suave que el de las Campus negras.",
            ),
            (
                "Relieve en el lateral",
                "La textura de la gamuza y los bordes de las franjas hacen "
                "visibles las capas incluso con una paleta clara.",
            ),
            (
                "Perfil ancho y bajo",
                "Los cordones gruesos equilibran la puntera redondeada. "
                "Con un jean recto se alcanza a ver toda la silueta.",
            ),
        ],
    ),

    # 5. Adidas Centennial
    crear_producto(
        5,
        "Adidas Centennial 8 Low Blanco-Gris",
        "Adidas",
        "$245.000",
        "v1796540557/Zapatilla_de_perfil_sobre_cemento_gris-2_nlfuie.png",
        descripcion=(
            "Adidas Centennial 8 Low en blanco y gris. Inspiradas en las canchas "
            "de baloncesto de los 70s, con diseño vintage y máxima comodidad."
        ),
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Perfil de básquet retro",
                "El corte bajo y la puntera redondeada recuperan la forma "
                "de las zapatillas de cancha de Adidas.",
            ),
            (
                "Paneles blanco y gris",
                "Los bloques grises separan las piezas blancas y dibujan "
                "el perfil del zapato de punta a talón.",
            ),
            (
                "Un clásico para denim",
                "La combinación fría de blanco y gris queda especialmente "
                "bien con jean azul lavado y medias blancas.",
            ),
        ],
    ),

    # 6. New Balance 550
    crear_producto(
        6,
        "New Balance 550 Blanco-Negro",
        "New Balance",
        "$240.000",
        "v1796540557/Zapatilla_KickVault_sobre_cemento_gris-4_z1yikz.png",
        descripcion=(
            "New Balance 550 en blanco y negro. Un clásico del baloncesto que "
            "regresó con todo. Piel premium y suela con amortiguación ENCAP."
        ),
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Silueta de cancha",
                "El perfil bajo y la base robusta conservan la forma "
                "de básquet que identifica a las 550.",
            ),
            (
                "La N como protagonista",
                "El logo lateral y los paneles superpuestos le dan "
                "profundidad al costado del zapato.",
            ),
            (
                "Blanco con acentos negros",
                "Los detalles oscuros destacan sobre la base clara. Con un "
                "pantalón negro, el blanco del par resalta desde la puntera.",
            ),
        ],
    ),

    # 7. Air Force 1 Akira
    crear_producto(
        7,
        'Air Force 1 Low "Akira" Grey/Green',
        "Nike",
        "$250.000",
        "v1796541506/Zapatilla_gris_verdosa_con_borde_plateado_wtrk7x.png",
        descripcion=(
            "Air Force 1 Low en tonos gris y verde, con un borde plateado "
            "que resalta el perfil del par."
        ),
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Gris con matiz verde",
                "La mezcla de gris y verde le da al modelo Akira un tono "
                "más apagado que el de unas Force blancas.",
            ),
            (
                "Contorno plateado",
                "El borde metálico recorre el costado y dibuja una línea "
                "de luz sobre los paneles gris verdoso.",
            ),
            (
                "Perfil bajo y robusto",
                "La suela gruesa equilibra el diseño del lateral. Un cargo "
                "grafito deja que el plateado se lleve la atención.",
            ),
        ],
    ),

    # 8. Air Force 1 Stüssy Supreme
    crear_producto(
        8,
        "Nike Air Force 1 Low x Stüssy Supreme – Gris",
        "Nike",
        "$250.000",
        "v1796541504/Zapatilla_crema_y_grafito_a_cuadros_qmff4u.png",
        descripcion=(
            "La silueta Air Force 1 Low combina tonos crema y grafito "
            "con paneles a cuadros."
        ),
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Paneles a cuadros",
                "El patrón cuadriculado interrumpe las piezas lisas "
                "y concentra el detalle en los laterales.",
            ),
            (
                "Crema y grafito",
                "El tono crema suaviza el contraste con el gris oscuro "
                "y hace que el estampado se distinga de cerca.",
            ),
            (
                "Cómo lucir el patrón",
                "El corte bajo queda bien con pantalón recto. Un denim liso "
                "deja visibles los cuadros sin recargar la pinta.",
            ),
        ],
    ),

    # 9. Air Force 1 Chrome Hearts
    crear_producto(
        9,
        "Nike Air Force 1 Low x Chrome Hearts – Negro/Gris/Verde",
        "Nike",
        "$250.000",
        "v1796541503/Zapatilla_negra_gris_con_cruces_verdes_wavzjs.png",
        descripcion=(
            "Base negra y gris con cruces verdes que resaltan "
            "en los laterales del par."
        ),
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Cruces verdes",
                "Los motivos en forma de cruz ponen el acento de color en "
                "los laterales y se distinguen sobre el fondo oscuro.",
            ),
            (
                "Capas en negro y gris",
                "Los dos tonos separan visualmente los paneles y enmarcan "
                "las cruces que le dan identidad al modelo.",
            ),
            (
                "Una pinta con contraste",
                "Con jean negro y camiseta gris, el verde del par queda "
                "como único toque de color.",
            ),
        ],
    ),

    # 10. Air Force 1 The North Face BAPE
    crear_producto(
        10,
        "Nike Air Force 1 Low x The North Face BAPE – Negro/Blanco",
        "Nike",
        "$250.000",
        "v1796541503/Peque%C3%B1o_swoosh_blanco_en_la_puntera_qavnm1.png",
        descripcion=(
            "Air Force 1 Low en negro y blanco, con un pequeño "
            "Swoosh blanco en la puntera."
        ),
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Contraste negro y blanco",
                "Las piezas claras y oscuras marcan los cambios de panel "
                "a lo largo de la silueta AF1 Low.",
            ),
            (
                "Mini Swoosh delantero",
                "El pequeño Swoosh blanco cerca de la puntera se aprecia "
                "incluso mirando el par desde arriba.",
            ),
            (
                "Perfil de calle",
                "La base gruesa sostiene visualmente un pantalón ancho. "
                "Doblar un poco la bota deja ver el detalle delantero.",
            ),
        ],
    ),

    # 11. Foamposite blanca
    crear_producto(
        11,
        "Nike Air Force 1 Low Foamposite Pro Cup – Triple White",
        "Nike",
        "$250.000",
        "v1796541503/Zapatilla_blanca_con_suela_azul_hielo_bzuqkx.png",
        descripcion=(
            "Air Force 1 Low de exterior blanco con una suela "
            "en tono azul hielo."
        ),
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Exterior blanco continuo",
                "Los paneles claros se funden a la vista y hacen que se "
                "aprecie la forma moldeada de la parte superior.",
            ),
            (
                "Suela azul hielo",
                "El borde azulado bajo la base blanca le da al perfil un "
                "contraste frío que se nota especialmente de lado.",
            ),
            (
                "Líneas del Foamposite",
                "Las curvas del costado le dan un acabado más escultórico "
                "a esta versión de la Air Force 1.",
            ),
        ],
    ),

    # 12. New Balance 1906A Black / Dragon Berry
    crear_producto(
        12,
        "New Balance 1906A (Black / Dragon Berry)",
        "New Balance",
        "$270.000",
        "v1796878853/Zapatilla_en_perfil_sobre_cemento_gris-13_cz8ynr.png",
        caracteristicas=[
            (
                "Diseño deconstruido",
                "Capas sintéticas brillantes asimétricas y costuras expuestas "
                "sobre malla transpirable que le dan un look callejero único.",
            ),
            (
                "Comodidad brutal",
                "Amortiguación ABZORB SBS en el talón, suela N-ergy "
                "y ajuste firme con sistema N-Lock.",
            ),
            (
                "Contraste Y2K",
                "Fondo magenta que resalta bajo la malla negra con toda la "
                "vibra tech-runner, perfecto para llevar con baggy jeans o cargos.",
            ),
        ],
    ),

    # 13. Nike Initiator gris
    crear_producto(
        13,
        "Nike Initiator (Anthracite / Smoke Grey)",
        "Nike",
        "$260.000",
        "v1796878853/Zapatilla_en_perfil_sobre_fondo_gris-6_grmkv9.png",
        caracteristicas=[
            (
                "Estética retro-running",
                "Malla gris transpirable con superposiciones sintéticas en "
                "negro y plata metalizado que le dan toda la vibra noventera "
                "y dosmilera.",
            ),
            (
                "Pisada súper suave",
                "Entresuela gruesa de espuma acolchada y suela con ranuras "
                "de flexión para caminar cómodo todo el día.",
            ),
            (
                "Detalles que destacan",
                "Swoosh lateral con borde blanco en contraste, mini Swoosh "
                "en la puntera y franja superior con bloques reflectivos "
                "que resaltan con la luz.",
            ),
        ],
    ),

    # 14. Nike Initiator plata y rojo
    crear_producto(
        14,
        "Nike Initiator (Metallic Silver / Red)",
        "Nike",
        "$260.000",
        "v1796878852/Zapatilla_lateral_sobre_cemento_gris-10_llmwqh.png",
        caracteristicas=[
            (
                "Vibra Y2K metalizada",
                "Malla blanca/gris clara con paneles en plata brillante y "
                "acentos en rojo intenso que le dan ese toque retro-futurista "
                "que está súper pegado.",
            ),
            (
                "Comodidad todoterreno",
                "Entresuela gruesa de espuma suave, interior acolchado y suela "
                "con ranuras de flexión para caminar ligero todo el día.",
            ),
            (
                "Detalles brutales",
                'Swoosh negro brillante con borde rojo en contraste, bloque '
                'rojo en la entresuela y el detalle estampado de "GORE-TEX" '
                'en amarillo en la franja superior.',
            ),
        ],
    ),

    # 15. New Balance 1906A Tech Explosion
    crear_producto(
        15,
        "New Balance 1906A (Tech Explosion / White Silver Green)",
        "New Balance",
        "$270.000",
        "v1796878851/Zapatilla_de_perfil_sobre_cemento_gris-12_c9nh2b.png",
        caracteristicas=[
            (
                "Estética tech-runner deconstruida",
                "Malla crema/blanca abierta con superposiciones asimétricas "
                "en plata metalizado y gris oscuro que le dan un look "
                "futurista súper agresivo.",
            ),
            (
                "Amortiguación top",
                "Suela con cápsulas verdes ABZORB SBS en el talón, espuma "
                "ACTEVA LITE y ajuste firme con el sistema N-Lock en los cordones.",
            ),
            (
                "Detalles con carácter",
                "Entresuela en tono crema envejecido (vintage) con degradado "
                "durazno suave y acabados metálicos que destacan en cualquier "
                "outfit urbano.",
            ),
        ],
    ),

    # 16. Air Force 1 The North Face crema y gris
    crear_producto(
        16,
        "Nike Air Force 1 Low x The North Face (Cream / Charcoal Grey)",
        "Nike",
        "$260.000",
        "v1796878853/Zapatilla_lateral_sobre_cemento_gris-3_ve788h.png",
        caracteristicas=[
            (
                "Combinación de materiales",
                "Capellada que mezcla cuero texturizado en tono crema con "
                "paneles de gamuza gris oscuro en la puntera y los laterales "
                "para un contraste súper limpio.",
            ),
            (
                "Detalles exclusivos de collab",
                'Trae el logo de The North Face estampado en el talón, etiqueta '
                'co-branded en la lengüeta, bordado "NIKE AIR" en el costado '
                'y un llavero metálico colgante tipo chapa.',
            ),
            (
                "Suela clásica con toque distinto",
                "Entresuela crema con amortiguación Air tradicional rematada "
                "con suela inferior en tono gris azulado que le da un acabado "
                "único y fácil de combinar.",
            ),
        ],
    ),

    # 17. New Balance 1906A Thunder Brown
    crear_producto(
        17,
        "New Balance 1906A (Thunder Brown / Slate Grey)",
        "New Balance",
        "$270.000",
        "v1796878853/Zapatilla_en_perfil_sobre_fondo_gris-4_x0o9cs.png",
        caracteristicas=[
            (
                "Paleta tierra y gris brutal",
                "Combina malla gris abierta con paneles superpuestos asimétricos "
                "en tonos café tierra (Thunder Brown) y gris pizarra que le dan "
                "un look súper versátil y callejero.",
            ),
            (
                "Tecnología de máxima comodidad",
                "Entresuela en tono crema envejecido con amortiguación ACTEVA "
                "LITE, cápsulas azul oscuro ABZORB SBS en el talón y suela "
                "N-ergy para absorber el impacto todo el día.",
            ),
            (
                "Acabados deconstruidos",
                'Costuras expuestas, detalles metálicos sutiles, logo "1906A" '
                'en relieve dorado y ajuste firme con sistema N-Lock en los cordones.',
            ),
        ],
    ),

    # 18. Air Force 1 CPFM blancas
    crear_producto(
        18,
        "Nike Air Force 1 Low x Cactus Plant Flea Market (CPFM) (Triple White)",
        "Nike",
        "$260.000",
        "v1796878851/Zapatilla_lateral_sobre_fondo_gris_mate-8_wro1xv.png",
        caracteristicas=[
            (
                "Letras gigantes en relieve",
                'Reemplaza el Swoosh tradicional por parches acolchados de gran '
                'tamaño inspirados en los Air More Uptempo con borde reflectivo '
                '("SUN" en este pie y "AIR" en el otro).',
            ),
            (
                "Cuero blanco premium",
                "Construcción monocromática en cuero texturizado suave con "
                "puntera perforada y suela clásica con amortiguación Nike Air.",
            ),
            (
                "Estilo único y exclusivo",
                "Una de las colaboraciones más buscadas del streetwear, súper "
                "limpia a primera vista pero con una presencia brutal apenas "
                "le da la luz.",
            ),
        ],
    ),

    # 19. Air Force 1 CPFM negras con borde blanco
    crear_producto(
        19,
        "Nike Air Force 1 Low x Cactus Plant Flea Market (CPFM) (Black / White)",
        "Nike",
        "$260.000",
        "v1796878851/Zapatilla_deportiva_lateral_sobre_cemento_gris-11_n7mjgr.png",
        caracteristicas=[
            (
                "Letras gigantes con borde blanco",
                'Parches acolchados de gran tamaño en el costado ("FLEA" en '
                'este pie y "AIR" en el otro) con ribete blanco en contraste '
                'que resalta muchísimo sobre el negro.',
            ),
            (
                "Cuero negro texturizado",
                'Construcción completa en cuero de grano grueso (tumbled leather) '
                'súper resistente, con chapa metálica "AF1" en los cordones y '
                'suela negra con amortiguación Nike Air.',
            ),
            (
                "Presencia brutal y fácil de combinar",
                "Mantiene la vibra limpia y todoterreno de unos Force negros "
                "clásicos, pero con el toque callejero y exclusivo de CPFM "
                "que no pasa desapercibido.",
            ),
        ],
    ),

    # 20. Air Force 1 vinotinto
    crear_producto(
        20,
        "Nike Air Force 1 '07 (Burgundy Crush)",
        "Nike",
        "$260.000",
        "v1796878853/Zapatilla_lateral_sobre_cemento_gris-2_ymcqq6.png",
        caracteristicas=[
            (
                "Gamuza suave en tono vinotinto",
                "Capellada completamente cubierta en gamuza de textura "
                "afelpada (suede) que le da un acabado elegante, distinto "
                "y con muchísima presencia.",
            ),
            (
                "Contraste brillante en el Swoosh",
                "Swoosh lateral y refuerzo trasero en charol (patent leather) "
                "vinotinto oscuro que resalta sobre el acabado mate de la gamuza.",
            ),
            (
                "Look monocromático brutal",
                "Suela completa en el mismo tono borgoña con amortiguación "
                "Nike Air, logrando un estilo limpio y fácil de elevar "
                "cualquier outfit.",
            ),
        ],
    ),

    # 21. Foamposite Triple Black con caja y medias Nike
    crear_producto(
        21,
        "Nike Air Force 1 Foamposite Pro Cup (Triple Black)",
        "Nike",
        "$260.000",
        "v1796878852/Zapatilla_en_perfil_sobre_cemento_gris-5_jaxtvj.png",
        caracteristicas=[
            (
                "Carcasa Foamposite mate sin costuras",
                "Estructura moldeada de una sola pieza en negro mate que "
                "resiste el desgaste, casi no se arruga y se mantiene "
                "impecable súper fácil.",
            ),
            (
                "Swoosh en relieve brillante",
                "Contraste brutal entre el acabado satinado del cuerpo y "
                "el Swoosh lateral hundido en negro charol reflectivo.",
            ),
            (
                "Detalles tácticos y comodidad",
                "Refuerzo en gamuza alrededor de los ojales, lengüeta "
                "acolchada de malla y suela Triple Black clásica con "
                "amortiguación Nike Air.",
            ),
        ],
    ),

    # 22. Air Force 1 Light Bone
    crear_producto(
        22,
        "Nike Air Force 1 '07 (Light Bone Suede / Glossy Swoosh)",
        "Nike",
        "$260.000",
        "v1796878853/Zapatilla_lateral_sobre_cemento_gris-1_qvvsmx.png",
        caracteristicas=[
            (
                "Gamuza suave en tono gris hueso",
                "Capellada completamente forrada en gamuza aterciopelada "
                "(suede) en un tono neutro clarito (Light Bone) que le da "
                "un aspecto súper limpio y elegante.",
            ),
            (
                "Swoosh brillante en contraste",
                "El Swoosh lateral viene con un acabado esmaltado/charol "
                "brillante (glossy) con efecto tridimensional que resalta "
                "muchísimo sobre el acabado mate de la gamuza.",
            ),
            (
                "Estilo monocromático versátil",
                "Suela completa en el mismo tono blanco hueso con amortiguación "
                "Nike Air, logrando un par finísimo que combina con absolutamente todo.",
            ),
        ],
    ),

    # 23. Air Force 1 negra clásica con el mismo kit de la blanca
    crear_producto(
        23,
        "Nike Air Force 1 '07 (Triple Black)",
        "Nike",
        "$260.000",
        "v1796878851/Zapatilla_en_perfil_sobre_cemento_gris-7_rvo7ho.png",
        incluye=KIT_AF1,
        foto_accesorios=FOTO_KIT_AF1,
        caracteristicas=[
            (
                "El clásico todoterreno",
                "Capellada completa en cuero negro liso con costuras tono "
                "sobre tono que combina con absolutamente cualquier pinta "
                "y aguanta el trote diario.",
            ),
            (
                "Comodidad garantizada",
                "Cuello acolchado suave, puntera perforada para "
                "transpirabilidad y entresuela robusta con amortiguación Nike Air.",
            ),
            (
                "Detalles icónicos",
                'Chapa metálica "AF1" en los cordones, Swoosh lateral clásico '
                'y suela completa en negro mate con tracción de pivote.',
            ),
        ],
    ),
]
