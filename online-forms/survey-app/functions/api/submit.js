// POST /api/submit
// Body: JSON with any of the question fields. All optional except 'language'.
// Inserts one anonymous row into D1. No IP, no user-agent, no cookies stored.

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
        "q1_vpn_access",
        "q2_quiz_difficulty",
        "q3_class_structure",
        "q4_teaching_pages",
        "q5_trae_training",
        "q6_lecture_vs_doing",
        "q7_suggestions_for_dan"
    ];
    const data = {};
    for (const key of allowed) {
        const v = body[key];
        if (typeof v === "string") {
            // Trim, cap length at 5000 chars per field, normalize language.
            let val = v.trim().slice(0, 5000);
            if (key === "language") val = val === "zh" ? "zh" : "en";
            if (val.length > 0) data[key] = val;
        }
    }

    // At least one answer must be present — otherwise it's an empty submission.
    const answerKeys = allowed.filter(k => k !== "language");
    const hasAny = answerKeys.some(k => data[k] !== undefined);
    if (!hasAny) return json({ error: "Please answer at least one question." }, 400);

    const columns = Object.keys(data);
    const placeholders = columns.map(() => "?").join(", ");
    const values = columns.map(k => data[k]);

    try {
        const result = await env.survey_db
            .prepare(`INSERT INTO submissions (${columns.join(", ")}) VALUES (${placeholders})`)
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