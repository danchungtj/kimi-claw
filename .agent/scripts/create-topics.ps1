# Topic 4: Genetics
 = @'
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Topic 4: Genetics - IB Biology</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%); min-height: 100vh; padding: 2rem 1rem; }
        .header { text-align: center; margin-bottom: 3rem; }
        .back-button { position: fixed; top: 2rem; left: 2rem; background: white; color: #1e3a5f; padding: 0.8rem 1.5rem; border-radius: 8px; text-decoration: none; font-weight: 600; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1); transition: all 0.3s ease; z-index: 100; }
        .back-button:hover { background: #1e3a5f; color: white; transform: translateX(-5px); }
        .header h1 { font-size: 3rem; color: #1e3a5f; margin-bottom: 0.5rem; text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.1); }
        .header p { font-size: 1.2rem; color: #2c5282; margin-bottom: 1rem; }
        .topic-badge { display: inline-block; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 0.5rem 1.5rem; border-radius: 25px; font-weight: 600; font-size: 1rem; }
        .container { max-width: 1200px; margin: 0 auto; }
        .subtopics-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 2rem; }
        .subtopic-card { background: white; border-radius: 12px; padding: 2rem; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1); transition: all 0.3s ease; cursor: pointer; text-decoration: none; color: inherit; display: block; position: relative; overflow: hidden; }
        .subtopic-card::before { content: ''; position: absolute; top: 0; left: 0; width: 100%; height: 4px; background: linear-gradient(90deg, #1e3a5f 0%, #c9a227 100%); }
        .subtopic-card:hover { transform: translateY(-8px); box-shadow: 0 12px 20px rgba(0, 0, 0, 0.15); border: 2px solid #c9a227; }
        .subtopic-number { font-size: 1.2rem; font-weight: bold; color: #c9a227; margin-bottom: 0.5rem; }
        .subtopic-icon { font-size: 2.5rem; margin-bottom: 1rem; }
        .subtopic-title { font-size: 1.5rem; color: #1e3a5f; margin-bottom: 0.8rem; font-weight: 600; }
        .subtopic-description { color: #666; line-height: 1.6; font-size: 0.95rem; margin-bottom: 1rem; }
        .subtopic-topics { list-style: none; padding: 0; }
        .subtopic-topics li { color: #2c5282; padding: 0.3rem 0; font-size: 0.9rem; }
        .subtopic-topics li::before { content: " "; color: #38a169; font-weight: bold; margin-right: 0.5rem; }
        @media (max-width: 768px) { .header h1 { font-size: 2rem; } .back-button { position: static; display: inline-block; margin-bottom: 2rem; } .subtopics-grid { grid-template-columns: 1fr; } }
    </style>
</head>
<body>
    <a href="index.html" class="back-button"> Back to Syllabus</a>
    <div class="container">
        <header class="header">
            <h1> Topic 4: Genetics</h1>
            <p>Inheritance and gene expression</p>
            <span class="topic-badge">IB Biology SL Topic</span>
        </header>
        <main>
            <div class="subtopics-grid">
                <a href="4-1-chromosomes-genes-proteins.html" class="subtopic-card">
                    <div class="subtopic-number">4.1</div>
                    <div class="subtopic-icon"></div>
                    <h3 class="subtopic-title">Chromosomes, Genes & Proteins</h3>
                    <p class="subtopic-description">Genetic information storage and expression</p>
                    <ul class="subtopic-topics">
                        <li>Chromosome structure</li>
                        <li>Gene loci</li>
                        <li>Alleles</li>
                        <li>Genome projects</li>
                    </ul>
                </a>
                <a href="4-2-translation.html" class="subtopic-card">
                    <div class="subtopic-number">4.2</div>
                    <div class="subtopic-icon"></div>
                    <h3 class="subtopic-title">Translation</h3>
                    <p class="subtopic-description">Protein synthesis from mRNA</p>
                    <ul class="subtopic-topics">
                        <li>Genetic code</li>
                        <li>Ribosome structure</li>
                        <li>tRNA function</li>
                        <li>Polypeptide formation</li>
                    </ul>
                </a>
                <a href="4-3-gene-mutations.html" class="subtopic-card">
                    <div class="subtopic-number">4.3</div>
                    <div class="subtopic-icon"></div>
                    <h3 class="subtopic-title">Gene Mutations</h3>
                    <p class="subtopic-description">Changes in DNA sequence</p>
                    <ul class="subtopic-topics">
                        <li>Point mutations</li>
                        <li>Frameshift mutations</li>
                        <li>Sickle cell anemia</li>
                        <li>Mutation consequences</li>
                    </ul>
                </a>
                <a href="4-4-theoretical-genetics.html" class="subtopic-card">
                    <div class="subtopic-number">4.4</div>
                    <div class="subtopic-icon"></div>
                    <h3 class="subtopic-title">Theoretical Genetics</h3>
                    <p class="subtopic-description">Mendelian inheritance patterns</p>
                    <ul class="subtopic-topics">
                        <li>Punnett squares</li>
                        <li>Monohybrid crosses</li>
                        <li>Dihybrid crosses</li>
                        <li>Test crosses</li>
                    </ul>
                </a>
                <a href="4-5-proteins.html" class="subtopic-card">
                    <div class="subtopic-number">4.5</div>
                    <div class="subtopic-icon"></div>
                    <h3 class="subtopic-title">Proteins</h3>
                    <p class="subtopic-description">Protein structure and function</p>
                    <ul class="subtopic-topics">
                        <li>Primary structure</li>
                        <li>Secondary structure</li>
                        <li>Tertiary structure</li>
                        <li>Quaternary structure</li>
                    </ul>
                </a>
                <a href="4-6-gene-expression.html" class="subtopic-card">
                    <div class="subtopic-number">4.6</div>
                    <div class="subtopic-icon"></div>
                    <h3 class="subtopic-title">Gene Expression</h3>
                    <p class="subtopic-description">Regulation of gene activity</p>
                    <ul class="subtopic-topics">
                        <li>Transcription factors</li>
                        <li>Epigenetics</li>
                        <li>Gene regulation</li>
                        <li>Environmental effects</li>
                    </ul>
                </a>
            </div>
        </main>
    </div>
</body>
</html>
'@
 | Out-File -FilePath "topic-4-genetics.html" -Encoding UTF8
