#!/usr/bin/env python3
"""
Autonomous Image Generation Pipeline
End-to-end orchestrator for extracting placeholders, generating images, and integrating into HTML

Usage:
    python autonomous_image_pipeline.py --html-dir ./IB-Physics
    python autonomous_image_pipeline.py --html-dir ./IB-Physics --batch-size 5 --poll-interval 300
"""

import os
import sys
import json
import subprocess
import argparse
import logging
from pathlib import Path
from datetime import datetime


def setup_logging(log_file: str):
    """Setup logging to both file and console"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s [%(levelname)s] %(message)s',
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler(sys.stdout)
        ]
    )


def run_command(cmd: list, description: str) -> tuple:
    """
    Run a command and return (success, output)
    """
    logging.info(f"Running: {description}")
    logging.info(f"Command: {' '.join(cmd)}")
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding='utf-8',
            check=False
        )
        
        if result.returncode == 0:
            logging.info(f"✓ {description} completed successfully")
            return True, result.stdout
        else:
            logging.error(f"✗ {description} failed with code {result.returncode}")
            logging.error(f"STDOUT: {result.stdout}")
            logging.error(f"STDERR: {result.stderr}")
            return False, result.stderr
    
    except Exception as e:
        logging.error(f"✗ {description} failed with exception: {e}")
        return False, str(e)


def phase_1_extract(html_dir: Path, prompts_file: Path, scripts_dir: Path) -> bool:
    """
    Phase 1: Extract placeholders from HTML files
    """
    logging.info("=" * 60)
    logging.info("PHASE 1: EXTRACT PLACEHOLDERS")
    logging.info("=" * 60)
    
    extract_script = scripts_dir / "extract_placeholders.py"
    
    cmd = [
        "python",
        str(extract_script),
        "--html-dir", str(html_dir),
        "--output", str(prompts_file)
    ]
    
    success, output = run_command(cmd, "Placeholder extraction")
    
    if success and prompts_file.exists():
        # Load and display summary
        with open(prompts_file, 'r', encoding='utf-8') as f:
            prompts = json.load(f)
        
        logging.info(f"Extracted {len(prompts)} placeholders")
        return True
    
    return False


def phase_2_generate(prompts_file: Path, output_dir: Path, scripts_dir: Path, 
                     batch_size: int, poll_interval: int, progress_file: Path) -> bool:
    """
    Phase 2: Generate images using heartbeat polling
    """
    logging.info("=" * 60)
    logging.info("PHASE 2: GENERATE IMAGES")
    logging.info("=" * 60)
    
    generate_script = scripts_dir / "heartbeat_batch_generate.py"
    
    cmd = [
        "python",
        str(generate_script),
        "--prompts", str(prompts_file),
        "--output-dir", str(output_dir),
        "--batch-size", str(batch_size),
        "--poll-interval", str(poll_interval),
        "--progress-file", str(progress_file)
    ]
    
    success, output = run_command(cmd, "Image generation")
    
    return success


def phase_3_integrate(prompts_file: Path, images_dir: Path, base_dir: Path, 
                      scripts_dir: Path, report_file: Path) -> bool:
    """
    Phase 3: Integrate images into HTML files
    """
    logging.info("=" * 60)
    logging.info("PHASE 3: INTEGRATE IMAGES")
    logging.info("=" * 60)
    
    integrate_script = scripts_dir / "integrate_images.py"
    
    cmd = [
        "python",
        str(integrate_script),
        "--prompts", str(prompts_file),
        "--images-dir", str(images_dir),
        "--base-dir", str(base_dir),
        "--report", str(report_file)
    ]
    
    success, output = run_command(cmd, "Image integration")
    
    if success and report_file.exists():
        # Load and display summary
        with open(report_file, 'r', encoding='utf-8') as f:
            report = json.load(f)
        
        logging.info(f"Integration summary:")
        logging.info(f"  Total: {report['total_placeholders']}")
        logging.info(f"  Integrated: {report['integrated']}")
        logging.info(f"  Failed: {report['failed']}")
        logging.info(f"  Missing images: {report['images_missing']}")
        
        return report['failed'] == 0
    
    return False


def main():
    parser = argparse.ArgumentParser(
        description='Autonomous image generation pipeline',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Complete autonomous workflow:
  1. Extract placeholders from HTML files
  2. Generate images via WaveSpeed API (batch + heartbeat polling)
  3. Integrate images into HTML files
  4. Verify completion

Example:
  python autonomous_image_pipeline.py --html-dir ./IB-Physics
  
  # Walk away for 40 hours, return to fully integrated pages!
        """
    )
    
    parser.add_argument('--html-dir', required=True, help='Directory containing HTML files')
    parser.add_argument('--output-dir', help='Output directory for images (default: {html-dir}/images)')
    parser.add_argument('--batch-size', type=int, default=3, help='Images to submit at once (default: 3)')
    parser.add_argument('--poll-interval', type=int, default=180, help='Poll interval in seconds (default: 180 = 3 min)')
    parser.add_argument('--log-file', default='pipeline.log', help='Log file (default: pipeline.log)')
    parser.add_argument('--prompts-file', default='prompts.json', help='Prompts file (default: prompts.json)')
    parser.add_argument('--progress-file', default='generation_progress.json', help='Progress file (default: generation_progress.json)')
    parser.add_argument('--report-file', default='integration_report.json', help='Report file (default: integration_report.json)')
    parser.add_argument('--skip-extract', action='store_true', help='Skip extraction (use existing prompts.json)')
    parser.add_argument('--skip-generate', action='store_true', help='Skip generation (use existing images)')
    parser.add_argument('--skip-integrate', action='store_true', help='Skip integration (only extract and generate)')
    
    args = parser.parse_args()
    
    # Setup paths
    html_dir = Path(args.html_dir).resolve()
    output_dir = Path(args.output_dir) if args.output_dir else (html_dir / "images")
    output_dir = output_dir.resolve()
    
    prompts_file = Path(args.prompts_file).resolve()
    progress_file = Path(args.progress_file).resolve()
    report_file = Path(args.report_file).resolve()
    log_file = Path(args.log_file).resolve()
    
    # Get scripts directory (same directory as this script)
    scripts_dir = Path(__file__).parent.resolve()
    
    # Setup logging
    setup_logging(str(log_file))
    
    # Pipeline start
    start_time = datetime.now()
    
    logging.info("=" * 60)
    logging.info("AUTONOMOUS IMAGE GENERATION PIPELINE")
    logging.info("=" * 60)
    logging.info(f"HTML Directory: {html_dir}")
    logging.info(f"Output Directory: {output_dir}")
    logging.info(f"Batch Size: {args.batch_size}")
    logging.info(f"Poll Interval: {args.poll_interval}s ({args.poll_interval/60:.1f} min)")
    logging.info(f"Log File: {log_file}")
    logging.info(f"Started: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
    logging.info("=" * 60)
    
    # Create output directory
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Phase 1: Extract
    if not args.skip_extract:
        if not phase_1_extract(html_dir, prompts_file, scripts_dir):
            logging.error("Phase 1 (Extract) failed. Aborting pipeline.")
            return 1
    else:
        logging.info("Skipping Phase 1 (Extract) - using existing prompts.json")
    
    # Phase 2: Generate
    if not args.skip_generate:
        if not phase_2_generate(prompts_file, output_dir, scripts_dir, 
                                args.batch_size, args.poll_interval, progress_file):
            logging.error("Phase 2 (Generate) failed. Aborting pipeline.")
            return 1
    else:
        logging.info("Skipping Phase 2 (Generate) - using existing images")
    
    # Phase 3: Integrate
    if not args.skip_integrate:
        if not phase_3_integrate(prompts_file, output_dir, html_dir, scripts_dir, report_file):
            logging.warning("Phase 3 (Integrate) completed with some failures. Check report.")
    else:
        logging.info("Skipping Phase 3 (Integrate)")
    
    # Pipeline complete
    end_time = datetime.now()
    duration = end_time - start_time
    
    logging.info("=" * 60)
    logging.info("PIPELINE COMPLETE")
    logging.info("=" * 60)
    logging.info(f"Started: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
    logging.info(f"Ended: {end_time.strftime('%Y-%m-%d %H:%M:%S')}")
    logging.info(f"Duration: {duration}")
    logging.info(f"Log: {log_file}")
    logging.info(f"Report: {report_file}")
    logging.info("=" * 60)
    
    return 0


if __name__ == "__main__":
    exit(main())
