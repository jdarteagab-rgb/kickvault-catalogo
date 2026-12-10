BASE_IMAGENES = "https://res.cloudinary.com/mgqbdz81/image/upload/"

FOTOS_KIT = {
    "Nike": BASE_IMAGENES + "v1796791605/Caja_Nike_Air_Force_1_y_calcetines_oxunwe.png",
    "Adidas": BASE_IMAGENES + "v1796791184/Caja_Adidas_y_calcetines_blancos_doblados_bbqqbw.png",
    "New Balance": BASE_IMAGENES + "v1796792762/Caja_New_Balance_con_calcetines_blancos_gjigy5.png",
}

TALLAS_36_44 = ["36", "37", "38", "39", "40", "41", "42", "43", "44"]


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
):
    """tallas=None permite consultar inventario por WhatsApp. Una lista vacía indica agotado."""
    return {
        "id": id,
        "nombre": nombre,
        "marca": marca,
        "precio": precio,
        "imagen": BASE_IMAGENES + imagen,
        "video": video,
        "tallas": list(tallas) if tallas is not None else None,
        "incluye": [
            f"Caja {marca}",
            f"Un par de medias {marca}",
        ],
        "foto_accesorios": FOTOS_KIT[marca],
        "descripcion": descripcion,
        "caracteristicas": [
            {"titulo": titulo, "detalle": detalle}
            for titulo, detalle in caracteristicas
        ],
    }


productos = [
    crear_producto(
        1,
        "Nike Air Force 1 '07",
        "Nike",
        "$200.000",
        "v1796540926/Air_Force_1_blanca_sobre_cemento_gris_ho4mhh.png",
        descripcion="Nike Air Force 1 calidad 1.1 importada. El clásico que nunca pasa de moda, disponible desde la talla 36 hasta la 44 europea. Suela gruesa y acabados de alta calidad.",
        tallas=TALLAS_36_44,
    ),
    crear_producto(
        2,
        "Adidas Campus 00 Beige-Negro",
        "Adidas",
        "$240.000",
        "v1796540557/Zapatilla_en_perfil_sobre_cemento_gris-3_hcqgaw.png",
        descripcion="Adidas Campus 00 en colorway beige y negro. Estilo retro de los 80s con materiales premium y suela de goma vulcanizada. Perfectas para el día a día.",
        tallas=TALLAS_36_44,
    ),
    crear_producto(
        3,
        "Adidas Campus 00 Beige-Verde",
        "Adidas",
        "$240.000",
        "v1796540557/Zapatilla_KickVault_sobre_cemento_gris-1_ibekee.png",
        descripcion="Adidas Campus 00 en colorway beige y verde. Un toque de color a tu outfit con la calidad y comodidad que caracteriza a Adidas.",
        tallas=TALLAS_36_44,
    ),
    crear_producto(
        4,
        "Adidas Campus 00 Beige-Blanco",
        "Adidas",
        "$240.000",
        "v1796540320/Zapatilla_centrada_sobre_suelo_de_cemento_bj1djf.png",
        descripcion="Adidas Campus 00 en colorway beige y blanco. La combinación perfecta de elegancia y estilo urbano. Ideales para cualquier ocasión.",
        tallas=TALLAS_36_44,
    ),
    crear_producto(
        5,
        "Adidas Centennial 8 Low Blanco-Gris",
        "Adidas",
        "$245.000",
        "v1796540557/Zapatilla_de_perfil_sobre_cemento_gris-2_nlfuie.png",
        descripcion="Adidas Centennial 8 Low en blanco y gris. Inspiradas en las canchas de baloncesto de los 70s, con diseño vintage y máxima comodidad.",
        tallas=TALLAS_36_44,
    ),
    crear_producto(
        6,
        "New Balance 550 Blanco-Negro",
        "New Balance",
        "$240.000",
        "v1796540557/Zapatilla_KickVault_sobre_cemento_gris-4_z1yikz.png",
        descripcion="New Balance 550 en blanco y negro. Un clásico del baloncesto que regresó con todo. Piel premium y suela con amortiguación ENCAP.",
        tallas=TALLAS_36_44,
    ),
    crear_producto(
        7,
        'Air Force 1 Low "Akira" Grey/Green',
        "Nike",
        "$250.000",
        "v1796541506/Zapatilla_gris_verdosa_con_borde_plateado_wtrk7x.png",
        descripcion="Air Force 1 Low en tonos gris y verde, con un borde plateado que resalta el perfil del par.",
        tallas=TALLAS_36_44,
    ),
    crear_producto(
        8,
        "Nike Air Force 1 Low x Stüssy Supreme – Gris",
        "Nike",
        "$250.000",
        "v1796541504/Zapatilla_crema_y_grafito_a_cuadros_qmff4u.png",
        descripcion="La silueta Air Force 1 Low combina tonos crema y grafito con paneles a cuadros.",
        tallas=TALLAS_36_44,
    ),
    crear_producto(
        9,
        "Nike Air Force 1 Low x Chrome Hearts – Negro/Gris/Verde",
        "Nike",
        "$250.000",
        "v1796541503/Zapatilla_negra_gris_con_cruces_verdes_wavzjs.png",
        descripcion="Base negra y gris con cruces verdes que resaltan en los laterales del par.",
        tallas=TALLAS_36_44,
    ),
    crear_producto(
        10,
        "Nike Air Force 1 Low x The North Face BAPE – Negro/Blanco",
        "Nike",
        "$250.000",
        "v1796541503/Peque%C3%B1o_swoosh_blanco_en_la_puntera_qavnm1.png",
        descripcion="Air Force 1 Low en negro y blanco, con un pequeño Swoosh blanco en la puntera.",
        tallas=TALLAS_36_44,
    ),
    crear_producto(
        11,
        "Nike Air Force 1 Low Foamposite Pro Cup – Triple White",
        "Nike",
        "$250.000",
        "v1796541503/Zapatilla_blanca_con_suela_azul_hielo_bzuqkx.png",
        descripcion="Air Force 1 Low de exterior blanco con una suela en tono azul hielo.",
        tallas=TALLAS_36_44,
    ),

    # NUEVAS REFERENCIAS

    crear_producto(
        12,
        "New Balance 1906A (Black / Dragon Berry)",
        "New Balance",
        "$270.000",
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
    crear_producto(
        13,
        "Nike Initiator (Anthracite / Smoke Grey)",
        "Nike",
        "$260.000",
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
    crear_producto(
        14,
        "Nike Initiator (Metallic Silver / Red)",
        "Nike",
        "$260.000",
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
    crear_producto(
        15,
        "New Balance 1906A (Tech Explosion / White Silver Green)",
        "New Balance",
        "$270.000",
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
    crear_producto(
        16,
        "Nike Air Force 1 Low x The North Face (Cream / Charcoal Grey)",
        "Nike",
        "$260.000",
        "v1796878853/Zapatilla_lateral_sobre_cemento_gris-3_ve788h.png",
        caracteristicas=[
            (
                "Combinación de materiales",
                "Capellada que mezcla cuero texturizado en tono crema con paneles de gamuza gris oscuro en la puntera y los laterales para un contraste súper limpio.",
            ),
            (
                "Detalles exclusivos de collab",
                'Trae el logo de The North Face estampado en el talón, etiqueta co-branded en la lengüeta, bordado "NIKE AIR" en el costado y un llavero metálico colgante tipo chapa.',
            ),
            (
                "Suela clásica con toque distinto",
                "Entresuela crema con amortiguación Air tradicional rematada con suela inferior en tono gris azulado que le da un acabado único y fácil de combinar.",
            ),
        ],
    ),
    crear_producto(
        17,
        "New Balance 1906A (Thunder Brown / Slate Grey)",
        "New Balance",
        "$270.000",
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
    crear_producto(
        18,
        "Nike Air Force 1 Low x Cactus Plant Flea Market (CPFM) (Triple White)",
        "Nike",
        "$260.000",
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
    crear_producto(
        19,
        "Nike Air Force 1 Low x Cactus Plant Flea Market (CPFM) (Black / White)",
        "Nike",
        "$260.000",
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
    crear_producto(
        21,
        "Nike Air Force 1 Foamposite Pro Cup (Triple Black)",
        "Nike",
        "$260.000",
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
    crear_producto(
        22,
        "Nike Air Force 1 '07 (Light Bone Suede / Glossy Swoosh)",
        "Nike",
        "$260.000",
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
    crear_producto(
        23,
        "Nike Air Force 1 '07 (Triple Black)",
        "Nike",
        "$200.000",
        "v1796878851/Zapatilla_en_perfil_sobre_cemento_gris-7_rvo7ho.png",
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
]
