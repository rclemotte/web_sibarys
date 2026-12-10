// Configuración: número de WhatsApp institucional en formato internacional, sin + ni espacios.
// Ejemplo: "595981123456". Mientras esté vacío, los botones de WhatsApp llevan al formulario.
const WHATSAPP = "";

document.addEventListener("DOMContentLoaded", () => {
  // Menú en celular
  const nav = document.querySelector(".nav");
  const btnMenu = document.querySelector(".btn-menu");
  if (nav && btnMenu) {
    btnMenu.addEventListener("click", () => {
      const abierto = nav.classList.toggle("abierto");
      btnMenu.setAttribute("aria-expanded", abierto ? "true" : "false");
    });
    nav.querySelectorAll(".nav-links a").forEach((a) =>
      a.addEventListener("click", () => nav.classList.remove("abierto"))
    );
  }

  // Botones de WhatsApp
  document.querySelectorAll("[data-whatsapp]").forEach((a) => {
    if (WHATSAPP) {
      a.href = `https://wa.me/${WHATSAPP}?text=${encodeURIComponent("Hola Sibarys, quisiera una cotización.")}`;
      a.target = "_blank";
      a.rel = "noopener";
    } else {
      a.href = a.dataset.whatsapp || "#contacto";
    }
  });

  // Pestañas (flota en Inicio, servicios en Servicios)
  document.querySelectorAll("[data-visor]").forEach((visor) => {
    const datos = JSON.parse(visor.querySelector("script[type='application/json']").textContent);
    const tabs = visor.querySelectorAll("[role='tab']");
    const set = (sel, val) => {
      visor.querySelectorAll(`[data-campo='${sel}']`).forEach((el) => {
        if (el.tagName === "IMG") {
          el.style.opacity = "0";
          setTimeout(() => {
            el.src = val.foto;
            el.alt = val.alt;
            el.style.objectPosition = val.pos || "center";
            el.onload = () => (el.style.opacity = "1");
          }, 150);
        } else {
          el.textContent = val[sel];
        }
      });
    };
    tabs.forEach((tab, i) => {
      tab.addEventListener("click", () => {
        tabs.forEach((t) => t.setAttribute("aria-selected", "false"));
        tab.setAttribute("aria-selected", "true");
        const d = datos[i];
        ["foto", "etiqueta", "nombre", "texto", "unidades", "num"].forEach((c) => set(c, d));
      });
    });
  });

  // Carrusel de la flota: pasa solo y también con flechas, puntos o pestañas
  document.querySelectorAll("[data-carrusel]").forEach((car) => {
    const seccion = car.closest("section");
    const slides = car.querySelectorAll(".slide-flota");
    const puntos = car.querySelectorAll(".punto-carrusel");
    const tabs = seccion ? seccion.querySelectorAll(".pestanas [role='tab']") : [];
    let actual = 0;
    let timer = null;
    const quieto = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const ir = (i) => {
      actual = (i + slides.length) % slides.length;
      slides.forEach((s, k) => {
        s.classList.toggle("activo", k === actual);
        s.setAttribute("aria-hidden", k === actual ? "false" : "true");
      });
      puntos.forEach((p, k) => (k === actual ? p.setAttribute("aria-current", "true") : p.removeAttribute("aria-current")));
      tabs.forEach((t, k) => t.setAttribute("aria-selected", k === actual ? "true" : "false"));
    };
    const parar = () => { clearInterval(timer); timer = null; };
    const arrancar = () => { if (!quieto && !timer) timer = setInterval(() => ir(actual + 1), 4500); };
    car.querySelector(".flecha-carrusel.izq")?.addEventListener("click", () => { ir(actual - 1); parar(); arrancar(); });
    car.querySelector(".flecha-carrusel.der")?.addEventListener("click", () => { ir(actual + 1); parar(); arrancar(); });
    puntos.forEach((p, k) => p.addEventListener("click", () => { ir(k); parar(); arrancar(); }));
    tabs.forEach((t, k) => t.addEventListener("click", () => { ir(k); parar(); arrancar(); }));
    car.addEventListener("mouseenter", parar);
    car.addEventListener("mouseleave", arrancar);
    car.addEventListener("focusin", parar);
    car.addEventListener("focusout", arrancar);
    // deslizar con el dedo
    let x0 = null;
    car.addEventListener("touchstart", (e) => { x0 = e.touches[0].clientX; parar(); }, { passive: true });
    car.addEventListener("touchend", (e) => {
      if (x0 !== null) { const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) ir(actual + (dx < 0 ? 1 : -1)); }
      x0 = null; arrancar();
    });
    arrancar();
  });

  // Video de portada: quieto si la persona pidió menos movimiento
  const video = document.querySelector(".video-portada");
  if (video && window.matchMedia("(prefers-reduced-motion: reduce)").matches) { video.removeAttribute("autoplay"); video.pause(); }

  // Formulario de cotización
  const form = document.querySelector(".formulario");
  if (form) {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const f = new FormData(form);
      const aviso = form.querySelector(".aviso-form");
      if (!f.get("nombre") || !f.get("telefono")) {
        aviso.textContent = "Complete al menos su nombre y teléfono.";
        return;
      }
      const texto =
        `Hola Sibarys, quisiera una cotización.\n` +
        `Nombre: ${f.get("nombre")}\nEmpresa: ${f.get("empresa") || "-"}\n` +
        `Teléfono: ${f.get("telefono")}\nServicio: ${f.get("servicio")}\n` +
        `Detalle: ${f.get("mensaje") || "-"}`;
      if (WHATSAPP) {
        window.open(`https://wa.me/${WHATSAPP}?text=${encodeURIComponent(texto)}`, "_blank", "noopener");
        aviso.textContent = "¡Listo! Se abrió WhatsApp con su solicitud.";
      } else {
        aviso.textContent = "Gracias. Muy pronto este formulario quedará habilitado.";
      }
    });
  }
});
