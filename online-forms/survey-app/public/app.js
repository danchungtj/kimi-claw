// Student-facing survey logic.
// - EN <-> 中文 toggle (persists choice in localStorage)
// - Collects form data, POSTs to /api/submit
// - Shows status messages in the active language

(() => {
    const body = document.body;

    // ---- Language toggle ----
    function setLang(lang) {
        body.setAttribute("data-lang", lang);
        localStorage.setItem("survey_lang", lang);
        document.getElementById("btn-en").classList.toggle("active", lang === "en");
        document.getElementById("btn-zh").classList.toggle("active", lang === "zh");
        document.getElementById("btn-en").setAttribute("aria-pressed", lang === "en");
        document.getElementById("btn-zh").setAttribute("aria-pressed", lang === "zh");
        // Sync text-area placeholders to the active language.
        document.querySelectorAll("textarea[data-placeholder-en]").forEach(t => {
            t.placeholder = lang === "zh" ? t.dataset.placeholderZh : t.dataset.placeholderEn;
        });
    }

    document.getElementById("btn-en").addEventListener("click", () => setLang("en"));
    document.getElementById("btn-zh").addEventListener("click", () => setLang("zh"));

    const saved = localStorage.getItem("survey_lang");
    setLang(saved === "en" ? "en" : "zh");

    // ---- Submit handler ----
    const form = document.getElementById("survey-form");
    const status = document.getElementById("status");
    const submitBtns = form.querySelectorAll(".submit-btn");

    const messages = {
        en: {
            sending:    "Sending your feedback…",
            success:    "Thank you! Your feedback has been recorded.",
            errorEmpty: "Please answer at least one question before submitting.",
            errorNet:   "Something went wrong. Please try again.",
            error429:   "Too many submissions from your network. Please wait a minute."
        },
        zh: {
            sending:    "正在提交反馈……",
            success:    "谢谢！你的反馈已经记录。",
            errorEmpty: "请至少回答一个问题再提交。",
            errorNet:   "提交失败，请再试一次。",
            error429:   "提交过于频繁，请稍等一分钟再试。"
        }
    };

    function t(key) {
        const lang = body.getAttribute("data-lang") === "zh" ? "zh" : "en";
        return messages[lang][key];
    }

    form.addEventListener("submit", async (e) => {
        e.preventDefault();
        status.className = "status";
        status.textContent = t("sending");
        submitBtns.forEach(b => b.disabled = true);

        const data = { language: body.getAttribute("data-lang") === "zh" ? "zh" : "en" };
        const fd = new FormData(form);
        for (const [k, v] of fd.entries()) {
            const s = String(v).trim();
            if (s.length > 0) data[k] = s;
        }

        const hasAny = Object.keys(data).some(k => k !== "language");
        if (!hasAny) {
            status.className = "status error";
            status.textContent = t("errorEmpty");
            submitBtns.forEach(b => b.disabled = false);
            return;
        }

        try {
            const res = await fetch("/api/submit", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(data)
            });

            if (res.status === 429) {
                status.className = "status error";
                status.textContent = t("error429");
            } else if (!res.ok) {
                status.className = "status error";
                status.textContent = t("errorNet");
            } else {
                status.className = "status success";
                status.textContent = t("success");
                form.reset();
            }
        } catch {
            status.className = "status error";
            status.textContent = t("errorNet");
        } finally {
            submitBtns.forEach(b => b.disabled = false);
        }
    });
})();