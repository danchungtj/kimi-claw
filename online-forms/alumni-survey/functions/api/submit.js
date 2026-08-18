// POST /api/submit
// Body: JSON with form fields. Required: english_name, graduation_year.
// Inserts one row into D1. No IP, no user-agent, no cookies stored.
// marketing_consent is optional; blank or omitted → treated as "no" (private).

export async function onRequestPost(context) {
    const { request, env } = context;

    let body;
    try {
        body = await request.json();
    } catch {
        return json({ error: "Invalid JSON" }, 400);
    }

    // Whitelist the columns we accept. Reject anything else silently.
    const allowed = [
        "language",
        "english_name",
        "graduation_year",
        "universities",
        "accomplishments",
        "wisdom",
        "marketing_consent"
    ];
    const data = {};
    for (const key of allowed) {
        const v = body[key];
        if (typeof v !== "string") continue;
        let val = v.trim();
        if (val.length === 0) continue;            // skip empty answers
        val = val.slice(0, 5000);                  // cap length per field
        if (key === "language")          val = val === "zh" ? "zh" : "en";
        if (key === "marketing_consent") val = val === "yes" ? "yes" : "no";
        data[key] = val;
    }

    // Required fields — English name and graduation year.
    if (!data.english_name || !data.graduation_year) {
        return json({
            error: "English name and graduation year are required."
        }, 400);
    }

    const columns = Object.keys(data);
    const placeholders = columns.map(() => "?").join(", ");
    const values = columns.map(k => data[k]);

    try {
        const result = await env.survey_db
            .prepare(`INSERT INTO alumni_submissions (${columns.join(", ")}) VALUES (${placeholders})`)
            .bind(...values)
            .run();

        return json({ ok: true, id: result.meta.last_row_id });
    } catch (err) {
        return json({ error: "Database error", detail: String(err) }, 500);
    }
}

function json(obj, status = 200) {
    return new Response(JSON.stringify(obj), {
        status,
        headers: { "Content-Type": "application/json" }
    });
}
