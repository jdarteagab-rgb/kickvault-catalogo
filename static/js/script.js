// TEMA DE LA PÁGINA
const botonTema = document.querySelector(".tema");

function aplicarTema(claro) {
    document.body.classList.toggle("tema-claro", claro);

    if (botonTema) {
        botonTema.textContent = claro ? "☾" : "☀";
        const etiqueta = claro ? "Activar tema oscuro" : "Activar tema claro";
        botonTema.setAttribute("aria-label", etiqueta);
        botonTema.title = etiqueta;
    }
}

// Si el navegador bloquea el almacenamiento, el tema funciona durante la visita.
let temaGuardado = null;

try {
    temaGuardado = localStorage.getItem("tema");
} catch {
    temaGuardado = null;
}

aplicarTema(temaGuardado === "light");

botonTema?.addEventListener("click", () => {
    const claro = !document.body.classList.contains("tema-claro");
    aplicarTema(claro);

    try {
        localStorage.setItem("tema", claro ? "light" : "dark");
    } catch {
        // El tema ya está aplicado en esta página.
    }
});


// ANIMACIÓN AL MOSTRAR PRODUCTOS
const movimientoReducido = window.matchMedia("(prefers-reduced-motion: reduce)");

function animarEntrada(elemento, retraso = 0) {
    if (movimientoReducido.matches || !elemento.animate) return;

    elemento.animate(
        [
            { opacity: 0.45, transform: "translateY(12px)" },
            { opacity: 1, transform: "translateY(0)" }
        ],
        {
            duration: 300,
            delay: retraso,
            easing: "ease-out"
        }
    );
}

if ("IntersectionObserver" in window && !movimientoReducido.matches) {
    const observador = new IntersectionObserver(entradas => {
        let orden = 0;

        entradas.forEach(entrada => {
            if (!entrada.isIntersecting) return;

            animarEntrada(entrada.target, Math.min(orden * 45, 180));
            observador.unobserve(entrada.target);
            orden++;
        });
    }, { threshold: 0.08 });

    document.querySelectorAll(".tarjeta").forEach(tarjeta => {
        observador.observe(tarjeta);
    });
}


// BUSCADOR Y FILTROS DE MARCA
const buscador = document.getElementById("buscar");

if (buscador) {
    const tarjetas = [...document.querySelectorAll("#productos .tarjeta")];
    const botonesMarca = document.querySelectorAll(".filtro");
    const resultado = document.getElementById("resultado-busqueda");

    let marcaActiva = "";

    function normalizar(texto) {
        return texto
            .normalize("NFD")
            .replace(/[\u0300-\u036f]/g, "")
            .trim()
            .toLowerCase();
    }

    function filtrarCatalogo() {
        const palabras = normalizar(buscador.value).split(/\s+/).filter(Boolean);
        let visibles = 0;

        tarjetas.forEach(tarjeta => {
            const marca = tarjeta.dataset.marca;
            const nombre = tarjeta.dataset.nombre;
            const contenido = normalizar(`${marca} ${nombre}`);

            const coincideMarca = !marcaActiva || marca === marcaActiva;
            const coincideTexto = palabras.every(palabra => contenido.includes(palabra));
            const mostrar = coincideMarca && coincideTexto;
            const estabaOculta = tarjeta.hidden;

            tarjeta.hidden = !mostrar;

            if (mostrar) {
                visibles++;
                if (estabaOculta) animarEntrada(tarjeta);
            }
        });

        if (!palabras.length && !marcaActiva) {
            resultado.textContent = "";
        } else if (visibles === 0) {
            resultado.textContent = "No encontramos pares con esa búsqueda. Prueba otra marca o modelo.";
        } else {
            resultado.textContent = visibles === 1
                ? "1 modelo disponible en esta búsqueda."
                : `${visibles} modelos en esta búsqueda.`;
        }
    }

    buscador.addEventListener("input", filtrarCatalogo);

    botonesMarca.forEach(boton => {
        boton.addEventListener("click", () => {
            marcaActiva = boton.dataset.marca;

            botonesMarca.forEach(opcion => {
                opcion.setAttribute("aria-pressed", String(opcion === boton));
            });

            filtrarCatalogo();
        });
    });
}


// SELECCIÓN DE TALLA Y WHATSAPP
const pedido = document.getElementById("pedido");

if (pedido) {
    const estadoTalla = document.getElementById("estado-talla");
    const textoPedido = document.getElementById("texto-pedido");

    function mostrarTalla(talla) {
        estadoTalla.textContent = `✓ Seleccionaste EU ${talla}`;
        estadoTalla.classList.add("elegida");
        textoPedido.textContent = `Consultar talla ${talla} por WhatsApp`;
    }

    pedido.addEventListener("change", evento => {
        if (evento.target.name !== "talla") return;

        mostrarTalla(evento.target.value);
        animarEntrada(estadoTalla);
    });

    // Algunos navegadores recuerdan la talla al volver desde otra pestaña.
    const seleccionPrevia = pedido.querySelector('input[name="talla"]:checked');
    if (seleccionPrevia) mostrarTalla(seleccionPrevia.value);

    pedido.addEventListener("submit", evento => {
        evento.preventDefault();

        const talla = new FormData(pedido).get("talla");

        if (!talla) {
            pedido.reportValidity();
            return;
        }

        const mensaje = [
            "¡Hola, KickVault! 👋",
            "Vi este par en el catálogo y quiero consultar disponibilidad.",
            "",
            `👟 Modelo: ${pedido.dataset.nombre}`,
            `📏 Talla: EU ${talla}`,
            `💰 Precio: ${pedido.dataset.precio}`,
            "",
            "¿Lo tienen disponible en esa talla?"
        ].join("\n");

        const enlace = new URL("https://wa.me/573145691025");
        enlace.searchParams.set("text", mensaje);

        window.open(enlace.href, "_blank", "noopener");
    });
}
