// GET /api/list — returns all alumni submissions, newest first.
// Used by the dashboard page to render a table and export to CSV.

export async function onRequestGet(context) {
    const { env } = context;

    try {
        const { results } = await env.survey_db
            .prepare(`
                SELECT id, submitted_at, language,
                       english_name, graduation_year,
                       universities, accomplishments, wisdom,
                       marketing_consent
                FROM alumni_submissions
                ORDER BY submitted_at DESC, id DESC
                LIMIT 1000
            `)
            .all();

        return new Response(JSON.stringify({ submissions: results }), {
            headers: {
                "Content-Type": "application/json",
                // Dashboard fetches often; never cache.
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
