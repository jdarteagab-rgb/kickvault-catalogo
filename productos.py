BASE_IMAGENES = "https://res.cloudinary.com/mgqbdz81/image/upload/"

TALLAS_36_44 = ["36", "37", "38", "39", "40", "41", "42", "43", "44"]

FOTOS_KIT = {
    "Nike": BASE_IMAGENES + "v1796791605/Caja_Nike_Air_Force_1_y_calcetines_oxunwe.png",
    "Adidas": BASE_IMAGENES + "v1796791184/Caja_Adidas_y_calcetines_blancos_doblados_bbqqbw.png",
    "New Balance": BASE_IMAGENES + "v1796792762/Caja_New_Balance_con_calcetines_blancos_gjigy5.png",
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
    # Con tallas=None, app.py muestra tallas EU para consultar por WhatsApp.
    # Una lista vacía indica que el modelo está agotado.
    if incluye is None:
        incluye = [f"Caja {marca}", f"Un par de medias {marca}"]

    return {
        "id": id,
        "nombre": nombre,
        "marca": marca,
        "precio": precio,
        "imagen": BASE_IMAGENES + imagen,
        "video": video,
        "tallas": list(tallas) if tallas is not None else None,
        "incluye": list(incluye),
        "foto_accesorios": foto_accesorios or FOTOS_KIT.get(marca, ""),
        "descripcion": descripcion,
        "caracteristicas": [
            {"titulo": titulo, "detalle": detalle}
            for titulo, detalle in caracteristicas
        ],
    }


productos = [
    # 01. Air Force 1 blanca clásica
    crear_producto(
        1,
        "Nike Air Force 1 '07",
        "Nike",
        "$183.000",
        "v1796540926/Air_Force_1_blanca_sobre_cemento_gris_ho4mhh.png",
        descripcion=(
            "Nike Air Force 1 calidad 1.1 importada. El clásico que nunca pasa de moda, "
            "disponible desde la talla 36 hasta la 44 europea. Suela gruesa y acabados de alta calidad."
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
                "Las hileras de perforaciones rompen la superficie lisa y le dan al frente ese acabado clásico de las AF1.",
            ),
            (
                "Silueta de cancha",
                "El corte bajo deja libre el tobillo y la suela gruesa le da peso visual al par, incluso debajo de un jean ancho.",
            ),
        ],
    ),

    # 02. Campus beige y negro
    crear_producto(
        2,
        "Adidas Campus 00 Beige-Negro",
        "Adidas",
        "$230.000",
        "v1796540557/Zapatilla_en_perfil_sobre_cemento_gris-3_hcqgaw.png",
        descripcion=(
            "Adidas Campus 00 en colorway beige y negro. Estilo retro de los 80s con "
            "materiales premium y suela de goma vulcanizada. Perfectas para el día a día."
        ),
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Beige con contraste negro",
                "Las tres franjas oscuras cortan el lateral beige y hacen que el diseño se lea desde lejos.",
            ),
            (
                "Textura de gamuza",
                "El acabado mate de la capellada le da profundidad al beige y destaca junto a los cordones gruesos.",
            ),
            (
                "Volumen dosmilero",
                "La lengüeta ancha y la punta redondeada quedan a la vista bajo la bota de un baggy jean.",
            ),
        ],
    ),

    # 03. Campus beige y verde
    crear_producto(
        3,
        "Adidas Campus 00 Beige-Verde",
        "Adidas",
        "$230.000",
        "v1796540557/Zapatilla_KickVault_sobre_cemento_gris-1_ibekee.png",
        descripcion=(
            "Adidas Campus 00 en colorway beige y verde. Un toque de color a tu outfit "
            "con la calidad y comodidad que caracteriza a Adidas."
        ),
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Franjas verde retro",
                "El verde resalta sobre el beige y le pone color al perfil sin quitarle protagonismo a la gamuza.",
            ),
            (
                "Cordones anchos",
                "La lazada gruesa llena el empeine y refuerza la silueta de skate de las Campus 00.",
            ),
            (
                "Tonos fáciles de combinar",
                "El beige recoge los tonos de un cargo arena y las franjas verdes contrastan con un denim azul oscuro.",
            ),
        ],
    ),

    # 04. Campus beige y blanco
    crear_producto(
        4,
        "Adidas Campus 00 Beige-Blanco",
        "Adidas",
        "$230.000",
        "v1796540320/Zapatilla_centrada_sobre_suelo_de_cemento_bj1djf.png",
        descripcion=(
            "Adidas Campus 00 en colorway beige y blanco. La combinación perfecta "
            "de elegancia y estilo urbano. Ideales para cualquier ocasión."
        ),
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Beige y blanco suave",
                "Las tres franjas blancas iluminan el lateral beige y dejan un contraste más suave que el de las Campus negras.",
            ),
            (
                "Relieve en el lateral",
                "La textura de la gamuza y los bordes de las franjas hacen visibles las capas incluso con una paleta clara.",
            ),
            (
                "Perfil ancho y bajo",
                "Los cordones gruesos equilibran la puntera redondeada. Con un jean recto se alcanza a ver toda la silueta.",
            ),
        ],
    ),

    # 05. Adidas Centennial
    crear_producto(
        5,
        "Adidas Centennial 8 Low Blanco-Gris",
        "Adidas",
        "$250.000",
        "v1796540557/Zapatilla_de_perfil_sobre_cemento_gris-2_nlfuie.png",
        descripcion=(
            "Adidas Centennial 8 Low en blanco y gris. Inspiradas en las canchas "
            "de baloncesto de los 70s, con diseño vintage y máxima comodidad."
        ),
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Perfil de básquet retro",
                "El corte bajo y la puntera redondeada recuperan la forma de las zapatillas de cancha de Adidas.",
            ),
            (
                "Paneles blanco y gris",
                "Los bloques grises separan las piezas blancas y dibujan el perfil del zapato de punta a talón.",
            ),
            (
                "Un clásico para denim",
                "La combinación fría de blanco y gris queda especialmente bien con jean azul lavado y medias blancas.",
            ),
        ],
    ),

    # 06. New Balance 550
    crear_producto(
        6,
        "New Balance 550 Blanco-Negro",
        "New Balance",
        "$230.000",
        "v1796540557/Zapatilla_KickVault_sobre_cemento_gris-4_z1yikz.png",
        descripcion=(
            "New Balance 550 en blanco y negro. Un clásico del baloncesto que regresó "
            "con todo. Piel premium y suela con amortiguación ENCAP."
        ),
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Silueta de cancha",
                "El perfil bajo y la base robusta conservan la forma de básquet que identifica a las 550.",
            ),
            (
                "La N como protagonista",
                "El logo lateral y los paneles superpuestos le dan profundidad al costado del zapato.",
            ),
            (
                "Blanco con acentos negros",
                "Los detalles oscuros destacan sobre la base clara. Con un pantalón negro, el blanco del par resalta desde la puntera.",
            ),
        ],
    ),

    # 07. Air Force 1 Akira
    crear_producto(
        7,
        'Air Force 1 Low "Akira" Grey/Green',
        "Nike",
        "$240.000",
        "v1796541506/Zapatilla_gris_verdosa_con_borde_plateado_wtrk7x.png",
        descripcion="Air Force 1 Low en tonos gris y verde, con un borde plateado que resalta el perfil del par.",
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Gris con matiz verde",
                "La mezcla de gris y verde le da al modelo Akira un tono más apagado que el de unas Force blancas.",
            ),
            (
                "Contorno plateado",
                "El borde metálico recorre el costado y dibuja una línea de luz sobre los paneles gris verdoso.",
            ),
            (
                "Perfil bajo y robusto",
                "La suela gruesa equilibra el diseño del lateral. Un cargo grafito deja que el plateado se lleve la atención.",
            ),
        ],
    ),

    # 08. Air Force 1 Stüssy Supreme
    crear_producto(
        8,
        "Nike Air Force 1 Low x Stüssy Supreme – Gris",
        "Nike",
        "$250.000",
        "v1796541504/Zapatilla_crema_y_grafito_a_cuadros_qmff4u.png",
        descripcion="La silueta Air Force 1 Low combina tonos crema y grafito con paneles a cuadros.",
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Paneles a cuadros",
                "El patrón cuadriculado interrumpe las piezas lisas y concentra el detalle en los laterales.",
            ),
            (
                "Crema y grafito",
                "El tono crema suaviza el contraste con el gris oscuro y hace que el estampado se distinga de cerca.",
            ),
            (
                "Cómo lucir el patrón",
                "El corte bajo queda bien con pantalón recto. Un denim liso deja visibles los cuadros sin recargar la pinta.",
            ),
        ],
    ),

    # 09. Chrome Hearts negra con cruces verdes
    crear_producto(
        9,
        "Nike Air Force 1 Low x Chrome Hearts – Negro/Gris/Verde",
        "Nike",
        "$260.000",
        "v1796541503/Zapatilla_negra_gris_con_cruces_verdes_wavzjs.png",
        descripcion="Base negra y gris con cruces verdes que resaltan en los laterales del par.",
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Cruces verdes",
                "Los motivos en forma de cruz ponen el acento de color en los laterales y se distinguen sobre el fondo oscuro.",
            ),
            (
                "Capas en negro y gris",
                "Los dos tonos separan visualmente los paneles y enmarcan las cruces que le dan identidad al modelo.",
            ),
            (
                "Una pinta con contraste",
                "Con jean negro y camiseta gris, el verde del par queda como único toque de color.",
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
        descripcion="Air Force 1 Low en negro y blanco, con un pequeño Swoosh blanco en la puntera.",
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Contraste negro y blanco",
                "Las piezas claras y oscuras marcan los cambios de panel a lo largo de la silueta AF1 Low.",
            ),
            (
                "Mini Swoosh delantero",
                "El pequeño Swoosh blanco cerca de la puntera se aprecia incluso mirando el par desde arriba.",
            ),
            (
                "Perfil de calle",
                "La base gruesa sostiene visualmente un pantalón ancho. Doblar un poco la bota deja ver el detalle delantero.",
            ),
        ],
    ),

    # 11. Foamposite Triple White
    crear_producto(
        11,
        "Nike Air Force 1 Low Foamposite Pro Cup – Triple White",
        "Nike",
        "$250.000",
        "v1796541503/Zapatilla_blanca_con_suela_azul_hielo_bzuqkx.png",
        descripcion="Air Force 1 Low de exterior blanco con una suela en tono azul hielo.",
        tallas=TALLAS_36_44,
        caracteristicas=[
            (
                "Exterior blanco continuo",
                "Los paneles claros se funden a la vista y hacen que se aprecie la forma moldeada de la parte superior.",
            ),
            (
                "Suela azul hielo",
                "El borde azulado bajo la base blanca le da al perfil un contraste frío que se nota especialmente de lado.",
            ),
            (
                "Líneas del Foamposite",
                "Las curvas del costado le dan un acabado más escultórico a esta versión de la Air Force 1.",
            ),
        ],
    ),

    # 12. New Balance 1906A Black / Dragon Berry
    crear_producto(
        12,
        "New Balance 1906A (Black / Dragon Berry)",
        "New Balance",
        "$260.000",
        "v1796878853/Zapatilla_en_perfil_sobre_cemento_gris-13_cz8ynr.png",
        caracteristicas=[
            (
                "Diseño deconstruido",
                "Capas sintéticas brillantes asimétricas y costuras expuestas sobre malla transpirable que le dan un look callejero único.",
            ),
            (
                "Comodidad brutal",
                "Amortiguación ABZORB SBS en el talón, suela N-ergy y ajuste firme con sistema N-Lock.",
            ),
            (
                "Contraste Y2K",
                "Fondo magenta que resalta bajo la malla negra con toda la vibra tech-runner, perfecto para llevar con baggy jeans o cargos.",
            ),
        ],
    ),

    # 13. Nike Initiator gris
    crear_producto(
        13,
        "Nike Initiator (Anthracite / Smoke Grey)",
        "Nike",
        "$240.000",
        "v1796878853/Zapatilla_en_perfil_sobre_fondo_gris-6_grmkv9.png",
        caracteristicas=[
            (
                "Estética retro-running",
                "Malla gris transpirable con superposiciones sintéticas en negro y plata metalizado que le dan toda la vibra noventera y dosmilera.",
            ),
            (
                "Pisada súper suave",
                "Entresuela gruesa de espuma acolchada y suela con ranuras de flexión para caminar cómodo todo el día.",
            ),
            (
                "Detalles que destacan",
                "Swoosh lateral con borde blanco en contraste, mini Swoosh en la puntera y franja superior con bloques reflectivos que resaltan con la luz.",
            ),
        ],
    ),

    # 14. Nike Initiator plata y rojo
    crear_producto(
        14,
        "Nike Initiator (Metallic Silver / Red)",
        "Nike",
        "$240.000",
        "v1796878852/Zapatilla_lateral_sobre_cemento_gris-10_llmwqh.png",
        caracteristicas=[
            (
                "Vibra Y2K metalizada",
                "Malla blanca/gris clara con paneles en plata brillante y acentos en rojo intenso que le dan ese toque retro-futurista que está súper pegado.",
            ),
            (
                "Comodidad todoterreno",
                "Entresuela gruesa de espuma suave, interior acolchado y suela con ranuras de flexión para caminar ligero todo el día.",
            ),
            (
                "Detalles brutales",
                'Swoosh negro brillante con borde rojo en contraste, bloque rojo en la entresuela y el detalle estampado de "GORE-TEX" en amarillo en la franja superior.',
            ),
        ],
    ),

    # 15. New Balance 1906A Tech Explosion
    crear_producto(
        15,
        "New Balance 1906A (Tech Explosion / White Silver Green)",
        "New Balance",
        "$260.000",
        "v1796878851/Zapatilla_de_perfil_sobre_cemento_gris-12_c9nh2b.png",
        caracteristicas=[
            (
                "Estética tech-runner deconstruida",
                "Malla crema/blanca abierta con superposiciones asimétricas en plata metalizado y gris oscuro que le dan un look futurista súper agresivo.",
            ),
            (
                "Amortiguación top",
                "Suela con cápsulas verdes ABZORB SBS en el talón, espuma ACTEVA LITE y ajuste firme con el sistema N-Lock en los cordones.",
            ),
            (
                "Detalles con carácter",
                "Entresuela en tono crema envejecido (vintage) con degradado durazno suave y acabados metálicos que destacan en cualquier outfit urbano.",
            ),
        ],
    ),

    # 16. The North Face crema/gris: foto y características actualizadas
    crear_producto(
        16,
        "Nike Air Force 1 Low x The North Face (Cream / Charcoal Grey)",
        "Nike",
        "$250.000",
        "v1796939790/Air_Force_1_crema_The_North_Face-2_t8v9t6.png",
        caracteristicas=[
            (
                "Combinación brutal de texturas",
                "Mezcla cuero texturizado de grano suave en tono crema (Sail) con paneles de gamuza gris oscuro en la puntera y los laterales para un contraste súper limpio.",
            ),
            (
                "Sellos exclusivos de collab",
                'Trae el logo de The North Face estampado en negro en el talón y el bordado "NIKE AIR" con efecto sombreado en el costado delantero.',
            ),
            (
                "Suela clásica con toque distinto",
                "Entresuela crema con amortiguación Nike Air rematada con suela inferior en tono gris azulado que le da un acabado único y fácil de combinar.",
            ),
        ],
    ),

    # 17. New Balance 1906A Thunder Brown
    crear_producto(
        17,
        "New Balance 1906A (Thunder Brown / Slate Grey)",
        "New Balance",
        "$260.000",
        "v1796878853/Zapatilla_en_perfil_sobre_fondo_gris-4_x0o9cs.png",
        caracteristicas=[
            (
                "Paleta tierra y gris brutal",
                "Combina malla gris abierta con paneles superpuestos asimétricos en tonos café tierra (Thunder Brown) y gris pizarra que le dan un look súper versátil y callejero.",
            ),
            (
                "Tecnología de máxima comodidad",
                "Entresuela en tono crema envejecido con amortiguación ACTEVA LITE, cápsulas azul oscuro ABZORB SBS en el talón y suela N-ergy para absorber el impacto todo el día.",
            ),
            (
                "Acabados deconstruidos",
                'Costuras expuestas, detalles metálicos sutiles, logo "1906A" en relieve dorado y ajuste firme con sistema N-Lock en los cordones.',
            ),
        ],
    ),

    # 18. Air Force 1 CPFM blanca
    crear_producto(
        18,
        "Nike Air Force 1 Low x Cactus Plant Flea Market (CPFM) (Triple White)",
        "Nike",
        "$250.000",
        "v1796878851/Zapatilla_lateral_sobre_fondo_gris_mate-8_wro1xv.png",
        caracteristicas=[
            (
                "Letras gigantes en relieve",
                'Reemplaza el Swoosh tradicional por parches acolchados de gran tamaño inspirados en los Air More Uptempo con borde reflectivo ("SUN" en este pie y "AIR" en el otro).',
            ),
            (
                "Cuero blanco premium",
                "Construcción monocromática en cuero texturizado suave con puntera perforada y suela clásica con amortiguación Nike Air.",
            ),
            (
                "Estilo único y exclusivo",
                "Una de las colaboraciones más buscadas del streetwear, súper limpia a primera vista pero con una presencia brutal apenas le da la luz.",
            ),
        ],
    ),

    # 19. Air Force 1 CPFM negra con blanco
    crear_producto(
        19,
        "Nike Air Force 1 Low x Cactus Plant Flea Market (CPFM) (Black / White)",
        "Nike",
        "$250.000",
        "v1796878851/Zapatilla_deportiva_lateral_sobre_cemento_gris-11_n7mjgr.png",
        caracteristicas=[
            (
                "Letras gigantes con borde blanco",
                'Parches acolchados de gran tamaño en el costado ("FLEA" en este pie y "AIR" en el otro) con ribete blanco en contraste que resalta muchísimo sobre el negro.',
            ),
            (
                "Cuero negro texturizado",
                'Construcción completa en cuero de grano grueso (tumbled leather) súper resistente, con chapa metálica "AF1" en los cordones y suela negra con amortiguación Nike Air.',
            ),
            (
                "Presencia brutal y fácil de combinar",
                "Mantiene la vibra limpia y todoterreno de unos Force negros clásicos, pero con el toque callejero y exclusivo de CPFM que no pasa desapercibido.",
            ),
        ],
    ),

    # 20. Air Force 1 Burgundy Crush
    crear_producto(
        20,
        "Nike Air Force 1 '07 (Burgundy Crush)",
        "Nike",
        "$260.000",
        "v1796878853/Zapatilla_lateral_sobre_cemento_gris-2_ymcqq6.png",
        caracteristicas=[
            (
                "Gamuza suave en tono vinotinto",
                "Capellada completamente cubierta en gamuza de textura afelpada (suede) que le da un acabado elegante, distinto y con muchísima presencia.",
            ),
            (
                "Contraste brillante en el Swoosh",
                "Swoosh lateral y refuerzo trasero en charol (patent leather) vinotinto oscuro que resalta sobre el acabado mate de la gamuza.",
            ),
            (
                "Look monocromático brutal",
                "Suela completa en el mismo tono borgoña con amortiguación Nike Air, logrando un estilo limpio y fácil de elevar cualquier outfit.",
            ),
        ],
    ),

    # 21. Foamposite Triple Black
    crear_producto(
        21,
        "Nike Air Force 1 Foamposite Pro Cup (Triple Black)",
        "Nike",
        "$250.000",
        "v1796878852/Zapatilla_en_perfil_sobre_cemento_gris-5_jaxtvj.png",
        caracteristicas=[
            (
                "Carcasa Foamposite mate sin costuras",
                "Estructura moldeada de una sola pieza en negro mate que resiste el desgaste, casi no se arruga y se mantiene impecable súper fácil.",
            ),
            (
                "Swoosh en relieve brillante",
                "Contraste brutal entre el acabado satinado del cuerpo y el Swoosh lateral hundido en negro charol reflectivo.",
            ),
            (
                "Detalles tácticos y comodidad",
                "Refuerzo en gamuza alrededor de los ojales, lengüeta acolchada de malla y suela Triple Black clásica con amortiguación Nike Air.",
            ),
        ],
    ),

    # 22. Air Force 1 Light Bone
    crear_producto(
        22,
        "Nike Air Force 1 '07 (Light Bone Suede / Glossy Swoosh)",
        "Nike",
        "$250.000",
        "v1796878853/Zapatilla_lateral_sobre_cemento_gris-1_qvvsmx.png",
        caracteristicas=[
            (
                "Gamuza suave en tono gris hueso",
                "Capellada completamente forrada en gamuza aterciopelada (suede) en un tono neutro clarito (Light Bone) que le da un aspecto súper limpio y elegante.",
            ),
            (
                "Swoosh brillante en contraste",
                "El Swoosh lateral viene con un acabado esmaltado/charol brillante (glossy) con efecto tridimensional que resalta muchísimo sobre el acabado mate de la gamuza.",
            ),
            (
                "Estilo monocromático versátil",
                "Suela completa en el mismo tono blanco hueso con amortiguación Nike Air, logrando un par finísimo que combina con absolutamente todo.",
            ),
        ],
    ),

    # 23. Air Force 1 negra clásica con el kit de la blanca
    crear_producto(
        23,
        "Nike Air Force 1 '07 (Triple Black)",
        "Nike",
        "$183.000",
        "v1796878851/Zapatilla_en_perfil_sobre_cemento_gris-7_rvo7ho.png",
        incluye=KIT_AF1,
        foto_accesorios=FOTO_KIT_AF1,
        caracteristicas=[
            (
                "El clásico todoterreno",
                "Capellada completa en cuero negro liso con costuras tono sobre tono que combina con absolutamente cualquier pinta y aguanta el trote diario.",
            ),
            (
                "Comodidad garantizada",
                "Cuello acolchado suave, puntera perforada para transpirabilidad y entresuela robusta con amortiguación Nike Air.",
            ),
            (
                "Detalles icónicos",
                'Chapa metálica "AF1" en los cordones, Swoosh lateral clásico y suela completa en negro mate con tracción de pivote.',
            ),
        ],
    ),

    # 24. NOCTA x Chrome Hearts blanca con herrajes plateados
    crear_producto(
        24,
        "Nike Air Force 1 Low x NOCTA x Chrome Hearts (Triple White)",
        "Nike",
        "$290.000",
        "v1796888971/Nike_AF1_blanca_en_vista_lateral_cixgn4.png",
        caracteristicas=[
            (
                "Herrajes de lujo estilo joyería",
                "Reemplaza los ojales tradicionales por argollas gruesas plateadas con el grabado gótico de Chrome Hearts, acompañadas de una chapa metálica redonda en la base de los cordones y puntas metálicas (aglets) grabadas.",
            ),
            (
                "Cuero blanco premium",
                "Construido sobre la base de cuero texturizado de alta calidad del AF1 Certified Lover Boy de Drake, logrando un acabado súper limpio, suave y resistente.",
            ),
            (
                "Exclusividad total en cada detalle",
                "Mantiene la estética minimalista Triple White de unos Force clásicos pero elevada con detalles metálicos pesados y herrajes de colección que destacan a primera vista.",
            ),
        ],
    ),

    # 25. Air Jordan 3 Cardinal Red
    crear_producto(
        25,
        "Air Jordan 3 Retro (Cardinal Red)",
        "Jordan",
        "$270.000",
        "v1796888977/Jordan_3_blanco-rojo_con_estampado_elefante-3_hduc7p.png",
        caracteristicas=[
            (
                "Cuero texturizado y Elephant Print clásico",
                "Capellada en cuero blanco de grano suave (tumbled leather) acompañada del icónico estampado de elefante en gris y negro en la puntera, el talón y los ojales.",
            ),
            (
                "Acentos en rojo cardenal y dorado",
                "Detalles en rojo intenso en la entresuela, el cuello interno y los ojales superiores, contrastados con ojales inferiores en tono dorado/curry claro (Light Curry).",
            ),
            (
                "Comodidad y legado OG",
                "Cámara de aire visible en el talón, cuello acolchado súper cómodo y caja especial a juego con el estampado de elefante.",
            ),
        ],
    ),

    # 26. Yeezy Boost 700 V2 Inertia
    crear_producto(
        26,
        "Adidas Yeezy Boost 700 V2 (Inertia)",
        "Adidas",
        "$250.000",
        "v1796888976/Yeezy_700_V2_Inertia_gris_y_coral-4_aa2cui.png",
        caracteristicas=[
            (
                "Capas premium en tonos gris azulado",
                "Mezcla malla transpirable con paneles curvos de gamuza y cuero suave en distintos matices de gris frío que le dan esa silueta robusta súper limpia.",
            ),
            (
                "Amortiguación Boost de punta a punta",
                "Entresuela gruesa que encapsula espuma Boost en toda la planta para una pisada súper suave, estable y cómoda todo el día.",
            ),
            (
                "Detalles que rompen el monocromo",
                "Dos cápsulas en tono coral/durazno vibrante en la entresuela, franjas laterales reflectivas 3M que brillan con la luz y suela en tono crema claro (gum).",
            ),
        ],
    ),

    # 27. Adidas Samba OG
    crear_producto(
        27,
        "Adidas Samba OG (Core Black / White / Gum)",
        "Adidas",
        "$240.000",
        "v1796888974/Samba_negra_con_rayas_blancas_suela_gum-6_yfvoxh.png",
        caracteristicas=[
            (
                "Clásico atemporal de perfil bajo",
                'Capellada en cuero negro suave con puntera en "T" de gamuza afelpada que le da ese toque retro futbolero súper limpio y versátil.',
            ),
            (
                "Detalles icónicos en contraste",
                'Tres franjas laterales dentadas en blanco, refuerzo blanco en el talón, etiqueta azul en la lengüeta y el grabado "SAMBA" en lámina dorada.',
            ),
            (
                "Suela color caramelo (Gum)",
                "Suela de caucho café oscuro con gran agarre que remata el look vintage y combina fácil con jeans, cargos o pantalones anchos.",
            ),
        ],
    ),

    # 28. Adidas Handball Spezial
    crear_producto(
        28,
        "Adidas Handball Spezial (Collegiate Navy / Clear Sky / Gum)",
        "Adidas",
        "$240.000",
        "v1796888978/Zapatilla_Spezial_azul_marino_con_franjas_celestes-2_genbw4.png",
        caracteristicas=[
            (
                "Gamuza suave en azul marino",
                'Capellada completamente cubierta en gamuza aterciopelada (suede) azul oscuro con puntera en "T" de doble costura que le da un acabado retro brutal y súper fino.',
            ),
            (
                "Contraste celeste y dorado",
                'Tres franjas dentadas y refuerzo trasero en azul cielo (Clear Sky), rematados con el grabado "SPEZIAL" y el trébol en lámina dorada en el costado y la lengüeta.',
            ),
            (
                "Suela color caramelo (Gum)",
                "Suela de caucho café oscuro de perfil bajo con excelente agarre que cierra el look vintage de los 70, ideal para combinar con jeans o pantalones anchos.",
            ),
        ],
    ),

    # 29. Air Jordan 1 Chicago
    crear_producto(
        29,
        "Air Jordan 1 Retro High OG (Chicago / Lost & Found)",
        "Jordan",
        "$230.000",
        "v1796888974/Zapatilla_Jordan_1_roja_blanca_y_negra-8_tezpd3.png",
        incluye=[
            "Caja Jordan",
            "Un par de medias Jordan",
            "Un par de cordones blancos extra",
        ],
        caracteristicas=[
            (
                "El colorway más icónico de la historia",
                "Combinación legendaria de cuero blanco con paneles en rojo intenso (Varsity Red) y detalles en negro en el Swoosh y el cuello alto.",
            ),
            (
                "Detalles OG auténticos",
                'Trae el logo Wings estampado en negro en el tobillo, etiqueta clásica "NIKE AIR" en rojo y blanco en la lengüeta de nailon y suela roja con entresuela blanca.',
            ),
            (
                "Cordones intercambiables incluidos",
                "Viene puesto con cordones negros y trae un par extra en blanco para cambiarle la vibra según la pinta que lleves.",
            ),
        ],
    ),

    # 30. New Balance 530
    crear_producto(
        30,
        "New Balance 530 (White / Silver Navy)",
        "New Balance",
        "$220.000",
        "v1796888972/New_Balance_530_en_blanco_y_marino-10_c2bdr8.png",
        caracteristicas=[
            (
                "Vibra retro-running ultraligera",
                "Malla blanca súper transpirable con paneles curvos en blanco y plata metalizado que le dan ese look noventero y dosmilero que está en tendencia.",
            ),
            (
                "Comodidad brutal para todo el día",
                "Entresuela gruesa con tecnología ABZORB en el talón para absorber el impacto y caminar súper suave sin cansar el pie.",
            ),
            (
                "Detalles finos en azul marino",
                'Bordes sutiles en azul oscuro alrededor de la "N" lateral, forro interno acolchado, tira trasera para calzar fácil y el detalle "530" en el costado.',
            ),
        ],
    ),

    # 31. ASICS Gel-NYC
    crear_producto(
        31,
        "ASICS Gel-NYC (Clay Grey / Black)",
        "ASICS",
        "$290.000",
        "v1796888975/ASICS_GEL-NYC_Clay_Grey_en_perfil_lateral-5_cgieop.png",
        caracteristicas=[
            (
                "Mezcla brutal de texturas",
                "Combina malla blanca abierta con paneles superpuestos en gamuza negra afelpada, cuero sintético gris y acentos en plata metalizado que le dan un look callejero cargado.",
            ),
            (
                "Amortiguación GEL de alto nivel",
                "Entresuela inspirada en los modelos de running de los 2000 con cápsulas visibles de tecnología GEL y espuma ligera para una pisada súper suave todo el día.",
            ),
            (
                "Estética tech-runner súper versátil",
                "Contraste limpio en blanco, gris y negro con cordones blancos que resaltan sobre la lengüeta negra, perfecto para combinar con baggy jeans, cargos o sudaderas.",
            ),
        ],
    ),

    # 32. Nike SB Dunk Low Tightbooth
    crear_producto(
        32,
        "Nike SB Dunk Low x Tightbooth (Black / White)",
        "Nike",
        "$250.000",
        "v1796888980/Zapatilla_negra_sobre_cemento_gris_hs5gwe.png",
        caracteristicas=[
            (
                "Textura grabada inspirada en la calle",
                "Superposiciones de cuero blanco con un patrón geométrico en relieve que imita las rejillas metálicas de las calles donde se patina, contrastadas sobre una base de gamuza negra suave.",
            ),
            (
                "Detalles exclusivos de la collab",
                'Lengüeta acolchada de malla negra con el logo "TIGHTBOOTH" grande, etiqueta naranja vibrante en el lateral del Swoosh y entresuela negra con suela blanca.',
            ),
            (
                "Comodidad y estilo skate",
                "Swoosh lateral en cuero texturizado, cuello acolchado súper cómodo para el uso diario y unidad Zoom Air en la plantilla para amortiguar cada pisada.",
            ),
        ],
    ),

    # 33. Vicinity Akimbo Low
    crear_producto(
        33,
        "Vicinity Akimbo Low (Triple White)",
        "Vicinity",
        "$260.000",
        "v1796888972/Vicinity_Akimbo_blanca_con_detalle_plateado-11_u4njkg.png",
        caracteristicas=[
            (
                "Logo lateral en relieve tipo hueso/flama",
                "Parche escultural grueso en los costados con costuras marcadas que reemplaza las franjas clásicas y le da una vibra súper agresiva y callejera.",
            ),
            (
                "Silueta robusta estilo skate",
                "Construcción completa en cuero blanco liso con lengüeta bien acolchada (puffy tongue), cordones gruesos y puntera perforada.",
            ),
            (
                "Blanco total con mucha presencia",
                "Aunque es monocromático Triple White y combina con todo, sus capas asimétricas y relieves hacen que resalte muchísimo más que un tenis blanco tradicional.",
            ),
        ],
    ),

    # 34. Air Jordan 1 Low Travis Scott
    crear_producto(
        34,
        "Air Jordan 1 Low OG x Travis Scott (Black Phantom)",
        "Jordan",
        "$250.000",
        "v1796888973/Zapatilla_negra_con_swoosh_invertido-9_cnukls.png",
        caracteristicas=[
            (
                "Swoosh invertido con costuras blancas",
                "El sello clásico de Travis Scott en el lateral en cuero negro, resaltado con costuras blancas en contraste por toda la silueta y la entresuela.",
            ),
            (
                "Mezcla de nobuk y gamuza negra",
                "Capellada monocromática en negro mate que combina gamuza suave en los paneles superiores con nobuk liso en la base para un acabado finísimo.",
            ),
            (
                "Detalles exclusivos de Cactus Jack",
                "Logo Wings bordado en blanco en un talón, el símbolo de la abeja en el otro, etiquetado Cactus Jack y una versatilidad brutal para combinar con cualquier pinta.",
            ),
        ],
    ),

    # 35. Puma Park Lifestyle
    crear_producto(
        35,
        "Puma Park Lifestyle (White / Warm White)",
        "Puma",
        "$260.000",
        "v1796888979/Zapatilla_Puma-180_blanca_sobre_cemento_gris_jtgqjc.png",
        caracteristicas=[
            (
                "Vibra skate robusta y limpia",
                "Silueta ancha inspirada en el skateboarding de los 2000 con lengüeta acolchada, cordones gruesos y suela de perfil alto súper cómoda.",
            ),
            (
                "Mezcla de texturas sutiles",
                "Combina paneles de cuero blanco liso con gamuza suave en tono gris hueso/crema (Warm White) en la puntera y el talón, además de malla transpirable en el costado.",
            ),
            (
                "Estilo minimalista súper versátil",
                "Formstrip lateral de Puma en blanco tono sobre tono que logra un look fresco, limpio y fácil de combinar con baggy jeans, pantalonetas o cargos.",
            ),
        ],
    ),

    # 36. Timberland negra en nobuk
    crear_producto(
        36,
        "Timberland 6-Inch Premium Boot (Black Nubuck)",
        "Timberland",
        "$270.000",
        "v1796939799/Bot%C3%ADn_negro_sobre_suelo_gris_c%C3%A1lido_x4ssgv.png",
        caracteristicas=[
            (
                "Nobuk negro mate de alta resistencia",
                "Capellada completa en cuero nobuk aterciopelado color negro intenso con costuras selladas cuádruples que le dan un look robusto, limpio y súper duradero.",
            ),
            (
                "Detalles clásicos que imponen",
                "Cuello superior acolchado en cuero liso negro, ojales hexagonales metálicos con cordones redondos resistentes y el icónico logo del árbol grabado en el talón.",
            ),
            (
                "Suela gruesa de máximo agarre",
                "Suela lug dentada completamente en negro que aporta altura, estabilidad y una vibra streetwear pesada ideal para combinar con baggy jeans o cargos.",
            ),
        ],
    ),

    # 37. Nike SB Dunk Low Parra
    crear_producto(
        37,
        "Nike SB Dunk Low OG QS x Parra (White / Pink Rise / Gym Red)",
        "Nike",
        "$250.000",
        "v1796939763/Nike_SB_Dunk_Parra_en_estudio-8_ldausf.png",
        caracteristicas=[
            (
                "Swoosh bordado en capas de felpa",
                "Reemplaza el logo tradicional por un Swoosh con relieve tipo toalla (chenille) en tres colores (rosado, rojo y azul rey) que le da una textura única y súper llamativa.",
            ),
            (
                "Arte exclusivo en el interior",
                "Forro interno y etiqueta de la lengüeta estampados con los patrones gráficos abstractos del artista holandés Piet Parra, logrando un contraste brutal sobre el cuero blanco limpio.",
            ),
            (
                "Detalles finos de colección",
                "Mini Swoosh azul bordado en la puntera, lengüeta acolchada estilo SB y suela blanca clásica que lo hace súper fácil de combinar sin perder ese toque artístico exclusivo.",
            ),
        ],
    ),

    # 38. Air Jordan 4 Purple Thunder
    crear_producto(
        38,
        "Air Jordan 4 Retro (Purple Thunder)",
        "Jordan",
        "$250.000",
        "v1796939786/Jordan_4_negro_y_morado_sobre_cemento-3_rcq88j.png",
        caracteristicas=[
            (
                "Contraste brutal en negro y morado",
                "Capellada completa en gamuza sintética/nobuk negro mate que resalta al máximo los acentos en morado vibrante (Purple) en la entresuela, los ojales tipo waffle y debajo de la malla lateral.",
            ),
            (
                "Detalles clásicos del AJ4",
                "Alas laterales de soporte en negro, cámara de aire visible en el talón, logo Jumpman en la lengüeta y el talón, además de su etiqueta colgante (hangtag) característica.",
            ),
            (
                "Silueta imponente y versátil",
                "Mantiene toda la vibra retro del básquet noventero con una combinación de colores oscura y llamativa que levanta cualquier pinta urbana con baggy jeans o cargos.",
            ),
        ],
    ),

    # 39. Air Jordan 4 Canyon Purple
    crear_producto(
        39,
        "Air Jordan 4 Retro (Canyon Purple)",
        "Jordan",
        "$250.000",
        "v1796939754/Jordan_4_Canyon_Purple_sobre_fondo_gris-10_wb6bby.png",
        caracteristicas=[
            (
                "Gamuza peluda en morado polvoriento",
                "Capellada cubierta completamente en gamuza de textura gruesa y afelpada (hairy suede) en tono morado uva que le da un acabado visual único y súper llamativo.",
            ),
            (
                "Acentos verde oliva salpicados",
                "Ojales superiores tipo waffle y paneles de la entresuela en verde musgo (Alligator Green) con salpicaduras negras (speckled), logrando una combinación de colores brutal.",
            ),
            (
                "Detalles contrastantes de lujo",
                "Alas laterales y refuerzo del talón en negro mate, cámara de aire visible en el talón y etiqueta negra en la lengüeta con el Jumpman en naranja vibrante (Safety Orange).",
            ),
        ],
    ),

    # 40. Air Force 1 Travis Scott crema y oliva
    crear_producto(
        40,
        "Nike Air Force 1 Low x Travis Scott (Sail / Olive)",
        "Nike",
        "$250.000",
        "v1796939759/Zapatilla_Air_Force_1_marfil_oliva-9_k0ivox.png",
        caracteristicas=[
            (
                "Cuero texturizado en tono crema (Sail)",
                "Capellada de grano suave en color blanco hueso con Swoosh lateral y suela inferior en verde oliva (Medium Olive) que logran una paleta tierra súper limpia.",
            ),
            (
                "Detalles exclusivos de Cactus Jack",
                "Trae la carita bordada de Cactus Jack en el costado del talón, mini Swoosh bordado en verde oliva/dorado en la puntera y una cadena metálica con dije colgante en los cordones.",
            ),
            (
                "Comodidad y versatilidad brutal",
                "Entresuela clásica con amortiguación Nike Air y tonos neutros que combinan sin esfuerzo con baggy jeans, cargos o cualquier pinta urbana.",
            ),
        ],
    ),

    # 41. Air Force 1 Travis Scott gris con suela miel
    crear_producto(
        41,
        "Nike Air Force 1 Low x Travis Scott (Light Grey Suede / Gum)",
        "Nike",
        "$250.000",
        "v1796939749/Air_Force_1_crema_sobre_fondo_gris-11_wxqndr.png",
        caracteristicas=[
            (
                "Gamuza suave en gris claro",
                "Capellada completamente cubierta en gamuza aterciopelada (suede) tono gris humo clarito que le da un acabado limpio, elegante y con mucha textura.",
            ),
            (
                "Detalles exclusivos de Cactus Jack",
                "Trae el logo de la carita de Cactus Jack bordado en negro en el talón, Swoosh lateral en cuero gris pizarra y un mini Swoosh blanco bordado en la puntera.",
            ),
            (
                "Suela color caramelo (Gum)",
                "Entresuela blanca con amortiguación Nike Air rematada con una suela de caucho miel que levanta todo el diseño y combina con cualquier pinta.",
            ),
        ],
    ),

    # 42. Timberland x Supreme Diamond Plate
    crear_producto(
        42,
        "Timberland 6-Inch Premium Waterproof Boot x Supreme (Diamond Plate Black)",
        "Timberland",
        "$290.000",
        "v1796939767/Bota_Supreme_negra_sobre_fondo_gris-7_ce1pbu.png",
        caracteristicas=[
            (
                "Relieve Diamond Plate en todo el nobuk",
                "Capellada en nobuk negro mate con textura grabada en patrón de rombos metálicos (diamond plate) que le da un acabado visual súper agresivo y distinto al de las botas tradicionales.",
            ),
            (
                "Etiqueta roja icónica de Supreme",
                "Detalle tejido de Supreme en rojo vibrante en el costado del talón que rompe el negro total y le da el sello callejero de colección.",
            ),
            (
                "Construcción robusta Triple Black",
                "Cuello acolchado en cuero negro liso, ojales hexagonales metálicos con cordones bicolores y suela gruesa dentada de máximo agarre ideal para combinar con baggy jeans o cargos.",
            ),
        ],
    ),

    # 43. Puma LaFrancé Triple Black
    crear_producto(
        43,
        "Puma LaFrancé (3x Black / Triple Black)",
        "Puma",
        "$270.000",
        "v1796939772/PUMA_LaFranc%C3%A9_negra_sobre_fondo_gris-6_qqkljv.png",
        caracteristicas=[
            (
                "Silueta chunky estilo skate de los 2000",
                "Diseño ancho y sobredimensionado creado junto a LaMelo Ball, con lengüeta súper acolchada y cordones extra gruesos (fat laces) en negro.",
            ),
            (
                "Relieves y mezcla de materiales en negro total",
                'Combina gamuza afelpada, cuero liso y malla texturizada con el monograma gótico "LF" en la lengüeta y el emblema "1-1-1" grabado en relieve sobre la puntera.',
            ),
            (
                "Suela envolvente de máxima presencia",
                "Suela gruesa de goma con tracción elevada e inscripciones grabadas de LaFrancé, ideal para llevar con baggy jeans, cargos o pantalones anchos.",
            ),
        ],
    ),

    # 44. Timberland negra en cuero liso mate
    crear_producto(
        44,
        "Timberland 6-Inch Premium Waterproof Boot (Black Smooth / Matte Leather)",
        "Timberland",
        "$270.000",
        "v1796939781/Bota_Timberland_negra_sobre_fondo_gris-4_e1ynah.png",
        caracteristicas=[
            (
                "Cuero liso negro mate impecable",
                "A diferencia de la versión en gamuza, esta trae una capellada en cuero liso de acabado mate sedoso que es mucho más fácil de limpiar, repele súper bien el agua y mantiene ese look Triple Black brutal.",
            ),
            (
                "Detalles clásicos que imponen",
                "Cuello superior acolchado en cuero negro brillante, costuras cuádruples reforzadas, ojales hexagonales oscuros y el icónico logo del árbol grabado en el costado del talón.",
            ),
            (
                "Suela gruesa de máximo agarre",
                "Suela lug dentada completamente en negro que aporta altura, estabilidad y una vibra streetwear pesada ideal para combinar con baggy jeans o cargos.",
            ),
        ],
    ),

    # 45. Timberland negra y roja
    crear_producto(
        45,
        "Timberland 6-Inch Premium Boot (Black / Red)",
        "Timberland",
        "$270.000",
        "v1796939746/Bota_Timberland_negra_y_roja_en_estudio-12_lolyew.png",
        caracteristicas=[
            (
                "Contraste brutal en negro y rojo",
                "Capellada en nobuk/cuero mate negro profundo que hace resaltar al máximo el cuello acolchado rojo vibrante, el logo del árbol bordado en el talón y las costuras cuádruples rojas.",
            ),
            (
                "Entresuela bicolor con carácter",
                "Suela gruesa dentada en negro rematada con una franja intermedia roja brillante (midsole) que le da un toque agresivo y callejero que rompe cualquier pinta oscura.",
            ),
            (
                "Detalles clásicos de resistencia",
                "Ojales metálicos hexagonales, cordones bicolores negros con puntos rojos y una construcción robusta ideal para llevar con baggy jeans, cargos o conjuntos streetwear.",
            ),
        ],
    ),

    # 46. Timberland gris y negra
    crear_producto(
        46,
        "Timberland 6-Inch Premium Boot (Grey / Black)",
        "Timberland",
        "$270.000",
        "v1796939794/Bota_Timberland_gris_lila_en_estudio-1_pdg3ra.png",
        caracteristicas=[
            (
                "Cuero liso mate en gris humo",
                "Capellada completa en cuero liso de acabado mate en tono gris medio (Medium Grey) con costuras cuádruples tono sobre tono, fácil de limpiar y súper versátil para cualquier pinta.",
            ),
            (
                "Contraste limpio en negro",
                "Cuello superior acolchado en cuero negro brillante, ojales metálicos hexagonales negros y cordones oscuros que le dan un look sobrio y moderno.",
            ),
            (
                "Suela bicolor de máximo agarre",
                "Entresuela gris oscuro combinada con suela dentada lug en negro que aporta altura, resistencia y una vibra streetwear brutal con jeans o cargos.",
            ),
        ],
    ),

    # 47. Louis Vuitton LV Skate
    crear_producto(
        47,
        "Louis Vuitton LV Skate Sneaker (Black / White)",
        "Louis Vuitton",
        "$260.000",
        "v1796939777/Zapatilla_LV_Skate_negra_y_blanca-5_i9as7z.png",
        caracteristicas=[
            (
                "Flor Monogram gigante en el costado",
                "Paneles superpuestos en cuero blanco recortado que dejan ver la flor icónica de Louis Vuitton en relieve sobre una base de malla técnica negra súper transpirable.",
            ),
            (
                "Vibra skate robusta de los 90",
                'Lengüeta extra acolchada con etiqueta "LV", cordones gruesos dobles en blanco y cuello súper cómodo que da esa silueta ancha con muchísima presencia.',
            ),
            (
                "Suela bicolor con detalles de lujo",
                "Entresuela blanca con inserciones negras estampadas con las flores Monogram en el talón, logrando un contraste Panda brutal que combina con cualquier outfit urbano.",
            ),
        ],
    ),
]
