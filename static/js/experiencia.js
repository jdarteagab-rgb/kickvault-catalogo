(() => {
    "use strict";

    const $ = selector => document.querySelector(selector);
    const movimientoReducido = window.matchMedia("(prefers-reduced-motion: reduce)");
    const telefono = "573145691025";

    function iniciarBrillo() {
        const logo = $(".logo-enlace");
        if (!logo || movimientoReducido.matches) return;

        try {
            if (!sessionStorage.getItem("kickvault-brillo")) {
                logo.classList.add("kv-brillo");
                sessionStorage.setItem("kickvault-brillo", "1");
            }
        } catch {
            // El catálogo también funciona con el almacenamiento desactivado.
        }
    }

    function iniciarPortada() {
        const portada = $(".portada");
        if (!portada) return;

        const pendientes = [...document.querySelectorAll('#productos [data-vendible="1"]')];
        const orden = [];
        let marcaAnterior = "";

        // Recorre todos los pares y alterna marcas mientras haya opciones.
        while (pendientes.length) {
            const otrasMarcas = pendientes.filter(par => par.dataset.marca !== marcaAnterior);
            const candidatos = otrasMarcas.length ? otrasMarcas : pendientes;
            const elegido = candidatos[Math.floor(Math.random() * candidatos.length)];

            orden.push(elegido);
            marcaAnterior = elegido.dataset.marca;
            pendientes.splice(pendientes.indexOf(elegido), 1);
        }

        if (!orden.length) return;

        const enlaceFoto = portada.querySelector(".portada-foto");
        const foto = enlaceFoto.querySelector("img");
        const botonPausa = $("#pausa");
        let indice = 0;
        let reproduciendo = orden.length > 1 && !movimientoReducido.matches;
        let visible = true;
        let temporizador;

        function mostrar(paso) {
            indice = (indice + paso + orden.length) % orden.length;

            const tarjeta = orden[indice];
            const nombre = tarjeta.dataset.nombre;

            $("#modelo-destacado").textContent = nombre;
            portada.querySelector(".marca").textContent = tarjeta.dataset.marca;
            portada.querySelector(".precio-portada").textContent =
                tarjeta.querySelector(".tarjeta-pie strong").textContent;

            portada.querySelectorAll("a").forEach(enlace => {
                enlace.href = tarjeta.href;
            });

            enlaceFoto.setAttribute("aria-label", "Ver " + nombre);
            foto.alt = nombre;
            foto.src = tarjeta.querySelector("img").src;

            if (paso && !movimientoReducido.matches && foto.animate) {
                foto.animate(
                    [
                        { transform: `translateX(${paso * 12}%)`, opacity: 0.45 },
                        { transform: "translateX(0)", opacity: 1 }
                    ],
                    { duration: 420, easing: "ease-out" }
                );
            }
        }

        function programar() {
            clearInterval(temporizador);
            botonPausa.textContent = reproduciendo ? "Pausar" : "Reproducir";

            if (reproduciendo) {
                temporizador = setInterval(() => {
                    if (visible && !document.hidden) mostrar(1);
                }, 6000);
            }
        }

        function moverAMano(paso) {
            reproduciendo = false;
            programar();
            mostrar(paso);
        }

        $("#anterior").addEventListener("click", () => moverAMano(-1));
        $("#siguiente").addEventListener("click", () => moverAMano(1));

        botonPausa.addEventListener("click", () => {
            reproduciendo = !reproduciendo;
            programar();
        });

        // Un cliente que entra con teclado puede leer la portada a su ritmo.
        portada.addEventListener("focusin", evento => {
            if (evento.target !== botonPausa && reproduciendo) {
                reproduciendo = false;
                programar();
            }
        });

        movimientoReducido.addEventListener("change", () => {
            if (movimientoReducido.matches) {
                reproduciendo = false;
                programar();
            }
        });

        let inicioX = 0;
        let inicioY = 0;

        enlaceFoto.addEventListener("touchstart", evento => {
            inicioX = evento.touches[0].clientX;
            inicioY = evento.touches[0].clientY;
        }, { passive: true });

        enlaceFoto.addEventListener("touchend", evento => {
            const dx = evento.changedTouches[0].clientX - inicioX;
            const dy = evento.changedTouches[0].clientY - inicioY;

            if (Math.abs(dx) > 55 && Math.abs(dx) > Math.abs(dy)) {
                if (evento.cancelable) evento.preventDefault();
                moverAMano(dx < 0 ? 1 : -1);
            }
        }, { passive: false });

        if ("IntersectionObserver" in window) {
            new IntersectionObserver(([entrada]) => {
                visible = entrada.isIntersecting;
            }).observe(portada);
        }

        $(".kv-controles").hidden = orden.length < 2;
        mostrar(0);
        programar();
    }

    function iniciarMovimientoFiltros() {
        const tarjetas = [...document.querySelectorAll("#productos .tarjeta")];
        if (!tarjetas.length) return;

        // script.js sigue gestionando el buscador y la marca seleccionada.
        // Medimos las tarjetas antes del filtro y animamos su nuevo lugar.
        function antesDelFiltro() {
            if (movimientoReducido.matches) return;

            const posiciones = new Map();
            tarjetas.forEach(tarjeta => {
                if (!tarjeta.hidden) {
                    posiciones.set(tarjeta, tarjeta.getBoundingClientRect());
                }
            });

            requestAnimationFrame(() => {
                posiciones.forEach((origen, tarjeta) => {
                    if (tarjeta.hidden || !tarjeta.animate) return;

                    const destino = tarjeta.getBoundingClientRect();
                    const dx = origen.left - destino.left;
                    const dy = origen.top - destino.top;

                    if (dx || dy) {
                        tarjeta.animate(
                            [
                                { transform: `translate(${dx}px, ${dy}px)` },
                                { transform: "translate(0, 0)" }
                            ],
                            { duration: 300, easing: "ease-out" }
                        );
                    }
                });
            });
        }

        $(".filtros")?.addEventListener("click", antesDelFiltro, true);
        $("#buscar")?.addEventListener("input", antesDelFiltro, true);
    }

    function iniciarGaleria() {
        const pista = $("#pista-fotos");
        if (!pista) return;

        const fotos = [...pista.querySelectorAll(".kv-foto > img")];
        const controles = [...document.querySelectorAll("[data-foto]")];
        const indicador = $(".kv-indicador");
        const visor = $("#visor");
        const ampliada = $("#ampliada");

        function indiceActual() {
            if (!pista.clientWidth) return 0;
            const indice = Math.round(pista.scrollLeft / pista.clientWidth);
            return Math.max(0, Math.min(indice, fotos.length - 1));
        }

        function actualizar() {
            const indice = indiceActual();
            const altura = fotos[indice]?.getBoundingClientRect().height;

            if (altura > 0) pista.style.height = `${altura}px`;

            controles.forEach((boton, i) => {
                boton.setAttribute("aria-pressed", String(i === indice));
            });

            if (indicador && pista.clientWidth) {
                const avance = Math.min(fotos.length - 1, Math.max(0, pista.scrollLeft / pista.clientWidth));
                indicador.style.setProperty("--kv-avance", `${avance * 100}%`);
            }
        }

        controles.forEach((boton, i) => {
            boton.addEventListener("click", () => {
                pista.scrollTo({
                    left: i * pista.clientWidth,
                    behavior: movimientoReducido.matches ? "auto" : "smooth"
                });
            });
        });

        fotos.forEach(foto => {
            foto.addEventListener("load", actualizar);
            foto.addEventListener("click", () => ampliar(foto));
        });

        pista.addEventListener("scroll", actualizar, { passive: true });
        window.addEventListener("resize", actualizar);
        actualizar();

        function centrarZoom() {
            const zona = visor.querySelector(".kv-scroll");
            zona.scrollLeft = (zona.scrollWidth - zona.clientWidth) / 2;
            zona.scrollTop = (zona.scrollHeight - zona.clientHeight) / 2;
        }

        function ampliar(foto) {
            if (!foto) return;
            ampliada.onload = centrarZoom;
            ampliada.alt = foto.alt;
            ampliada.src = foto.currentSrc || foto.src;
            visor.showModal();
            requestAnimationFrame(centrarZoom);
        }

        $("#zoom").addEventListener("click", () => ampliar(fotos[indiceActual()]));

        const interruptor = $("#puntos");
        if (!interruptor || !fotos.length) return;

        const nota = $("#detalle-foto");
        const detalles = [...document.querySelectorAll(".caracteristicas li")].slice(0, 2);
        const usadas = [];

        // Posiciones aproximadas para las fotos de perfil mirando a la izquierda.
        const zonas = [
            [/suela|amortiguación|pisada/i, [54, 70]],
            [/talón|trasero/i, [76, 55]],
            [/cordones|ojales|lengüeta|herrajes/i, [47, 49]],
            [/puntera/i, [26, 62]]
        ];

        const puntos = detalles.map((detalle, i) => {
            const titulo = detalle.querySelector("strong").textContent.replace(/:$/, "");
            const zona = zonas.find(([patron]) => patron.test(titulo));
            let [x, y] = zona ? zona[1] : [[38, 58], [66, 59]][i];

            if (usadas.some(posicion => Math.abs(posicion - x) < 15)) {
                x = x < 52 ? 68 : 34;
            }
            usadas.push(x);

            const boton = document.createElement("button");
            boton.type = "button";
            boton.className = "kv-pin";
            boton.hidden = true;
            boton.textContent = String(i + 1);
            boton.style.left = `${x}%`;
            boton.style.top = `${y}%`;
            boton.setAttribute("aria-label", titulo);
            boton.setAttribute("aria-controls", "detalle-foto");
            boton.setAttribute("aria-pressed", "false");

            boton.addEventListener("click", () => {
                puntos.forEach(p => p.setAttribute("aria-pressed", String(p === boton)));
                nota.textContent = detalle.textContent.trim().replace(/\s+/g, " ");
                nota.hidden = false;
            });

            fotos[0].parentElement.append(boton);
            return boton;
        });

        function mostrarPuntos(abiertos) {
            interruptor.setAttribute("aria-pressed", String(abiertos));
            interruptor.textContent = abiertos ? "Ocultar detalles" : "Ver detalles en la foto";
            puntos.forEach(punto => {
                punto.hidden = !abiertos;
                punto.setAttribute("aria-pressed", "false");
            });
            nota.hidden = true;
        }

        interruptor.addEventListener("click", () => {
            pista.scrollLeft = 0;
            mostrarPuntos(interruptor.getAttribute("aria-pressed") !== "true");
        });

        pista.addEventListener("scroll", () => {
            if (indiceActual() > 0) mostrarPuntos(false);
        }, { passive: true });
    }

    function iniciarFicha() {
        const nombre = $("#nombre-par")?.textContent.trim();
        if (!nombre) return;

        document.querySelectorAll(".kv-cerrar").forEach(boton => {
            boton.addEventListener("click", () => boton.closest("dialog").close());
        });

        $("#abrir-guia").addEventListener("click", () => $("#guia").showModal());

        const formulario = $("#medida");
        const campo = formulario.elements.cm;
        const resultado = $("#resultado-talla");
        const enviar = formulario.querySelector("button");
        const tallas = [...document.querySelectorAll("#guia tr[data-eu]")].map(fila => ({
            cm: Number(fila.dataset.cm),
            eu: fila.dataset.eu
        }));

        function actualizarTalla() {
            const entrada = campo.value.trim();
            const cm = Number(entrada.replace(",", "."));
            let talla;
            let mensaje = "";
            if (entrada) {
                if (!/^\d+(?:[.,]\d+)?$/.test(entrada)) {
                    mensaje = "Escribe la medida en centímetros, por ejemplo 24,5.";
                } else if (cm < tallas[0].cm || cm > tallas[tallas.length - 1].cm) {
                    mensaje = "Tu medida está fuera del rango de esta guía.";
                } else {
                    talla = tallas.find(fila => cm <= fila.cm);
                    mensaje = `Tu talla sugerida es ${talla.eu} EU.`;
                }
            }
            resultado.textContent = mensaje;
            enviar.disabled = !talla;
            return talla;
        }

        campo.addEventListener("input", actualizarTalla);
        actualizarTalla();
        formulario.addEventListener("submit", evento => {
            evento.preventDefault();
            const talla = actualizarTalla();
            if (!talla) return;
            const url = new URL(`https://wa.me/${telefono}`);
            url.searchParams.set("text",
                `Hola, KickVault. ¿Tienen ${nombre} en talla ${talla.eu} EU?`);
            window.open(url.href, "_blank", "noopener");
        });

        $("#compartir").addEventListener("click", async () => {
            const url = location.origin + location.pathname;
            const texto = `${nombre}\n${url}`;

            try {
                if (navigator.share) {
                    await navigator.share({ text: nombre, url });
                } else {
                    await navigator.clipboard.writeText(texto);
                    $("#aviso").textContent = "Nombre y enlace copiados.";
                }
            } catch (error) {
                if (error.name !== "AbortError") {
                    window.prompt("Copia el nombre y el enlace del par", texto);
                }
            }
        });

        iniciarGaleria();
    }

    iniciarBrillo();
    iniciarPortada();
    iniciarMovimientoFiltros();
    iniciarFicha();
})();
