// POST /api/delete
// Body: { "id": 42 }
// Deletes one alumni submission by id. Intended for teacher dashboard use only.

export async function onRequestPost(context) {
    const { request, env } = context;

    let body;
    try {
        body = await request.json();
    } catch {
        return json({ error: "Invalid JSON" }, 400);
    }

    const id = Number(body.id);
    if (!Number.isInteger(id) || id < 1) {
        return json({ error: "Invalid or missing id." }, 400);
    }

    try {
        const result = await env.survey_db
            .prepare("DELETE FROM alumni_submissions WHERE id = ?")
            .bind(id)
            .run();

        if (result.meta.changes === 0) {
            return json({ error: "No submission found with that id." }, 404);
        }

        return json({ ok: true, deleted: id });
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
