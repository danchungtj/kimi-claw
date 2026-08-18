// Alumni-facing survey logic.
// - EN <-> 中文 toggle (persists choice in localStorage)
// - Populates the graduation-year dropdown (2014-2023)
// - Validates required fields (english_name, graduation_year) client-side
// - POSTs to /api/submit, shows bilingual status messages

(() => {
    const body = document.body;

    // ---- Graduation-year dropdown (2014-2023) ----
    const yearSel = document.getElementById("graduation-year");
    for (let y = 2023; y >= 2014; y--) {
        const opt = document.createElement("option");
        opt.value = String(y);
        opt.textContent = String(y);
        yearSel.appendChild(opt);
    }

    // ---- Language toggle ----
    function setLang(lang) {
        body.setAttribute("data-lang", lang);
        localStorage.setItem("alumni_lang", lang);
        document.getElementById("btn-en").classList.toggle("active", lang === "en");
        document.getElementById("btn-zh").classList.toggle("active", lang === "zh");
        document.getElementById("btn-en").setAttribute("aria-pressed", lang === "en");
        document.getElementById("btn-zh").setAttribute("aria-pressed", lang === "zh");
        // Sync placeholders for text input + textareas to the active language.
        document.querySelectorAll("input[data-placeholder-en], textarea[data-placeholder-en]").forEach(el => {
            el.placeholder = lang === "zh" ? el.dataset.placeholderZh : el.dataset.placeholderEn;
        });
        // The year-select placeholder option text.
        const phOpt = yearSel.querySelector('option[data-placeholder="true"]');
        if (phOpt) phOpt.textContent = lang === "zh" ? "— 请选择 —" : "— Select —";
    }

    document.getElementById("btn-en").addEventListener("click", () => setLang("en"));
    document.getElementById("btn-zh").addEventListener("click", () => setLang("zh"));

    const saved = localStorage.getItem("alumni_lang");
    setLang(saved === "en" ? "en" : "zh");

    // ---- Submit handler ----
    const form = document.getElementById("survey-form");
    const status = document.getElementById("status");
    const submitBtns = form.querySelectorAll(".submit-btn");

    const messages = {
        en: {
            sending:    "Sending your update…",
            success:    "Thank you! Your update has been recorded.",
            errorReq:   "Please enter your English name and graduation year.",
            errorNet:   "Something went wrong. Please try again.",
            error429:   "Too many submissions from your network. Please wait a minute."
        },
        zh: {
            sending:    "正在提交……",
            success:    "谢谢！你的信息已提交。",
            errorReq:   "请填写你的英文姓名和毕业年份。",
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

        // Required fields — checked client-side and again server-side.
        if (!data.english_name || !data.graduation_year) {
            status.className = "status error";
            status.textContent = t("errorReq");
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
                // API returns 400 for missing required fields, but we checked above.
                status.className = "status error";
                const d = await res.json().catch(() => ({}));
                status.textContent = d.error || t("errorNet");
            } else {
                status.className = "status success";
                status.textContent = t("success");
                form.reset();
                // Reset the year-select placeholder option back to the placeholder.
                yearSel.value = "";
            }
        } catch {
            status.className = "status error";
            status.textContent = t("errorNet");
        } finally {
            submitBtns.forEach(b => b.disabled = false);
        }
    });
})();
