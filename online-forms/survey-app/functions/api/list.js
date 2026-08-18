// GET /api/list — returns all submissions, newest first.
// Used by the dashboard page to render a table and export to CSV.

export async function onRequestGet(context) {
    const { env } = context;

    try {
        const { results } = await env.survey_db
            .prepare(`
                SELECT id, submitted_at, language,
                       q1_vpn_access, q2_quiz_difficulty,
                       q3_class_structure, q4_teaching_pages,
                       q5_trae_training, q6_lecture_vs_doing,
                       q7_suggestions_for_dan
                FROM submissions
                ORDER BY submitted_at DESC, id DESC
                LIMIT 1000
            `)
            .all();

        return new Response(JSON.stringify({ submissions: results }), {
            headers: {
                "Content-Type": "application/json",
                // Dashboard fetches often; allow short browser cache.
                "Cache-Control": "no-store"
            }
        });
    } catch (err) {
        return new Response(JSON.stringify({ error: "Database error", detail: String(err) }), {
            status: 500,
            headers: { "Content-Type": "application/json" }
        });
    }
}