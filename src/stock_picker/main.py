#!/usr/bin/env python
import sys
import warnings
import os
import logging
from datetime import datetime
from typing import Dict, Any
import argparse

from stock_picker.crew import StockPicker
from stock_picker.config import ConfigManager

# Configure logging
def setup_logging():
    """Set up logging configuration."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('stock_picker.log'),
            logging.StreamHandler(sys.stdout)
        ]
    )

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

def run(sector: str = None, **kwargs) -> None:
    """
    Run the research crew.
    
    Args:
        sector: The sector to research (default: Technology)
        **kwargs: Additional configuration options
    """
    logger = logging.getLogger(__name__)
    
    try:
        # Load and validate configuration
        config_manager = ConfigManager()
        if not config_manager.validate():
            logger.error("Configuration validation failed")
            sys.exit(1)
        
        # Get crew inputs
        crew_inputs = config_manager.get_crew_inputs(sector=sector, **kwargs)
        
        logger.info(f"Starting stock picker analysis for sector: {crew_inputs['sector']}")
        logger.info(f"Research depth: {crew_inputs['research_depth']}")
        logger.info(f"Max companies: {crew_inputs['max_companies']}")
        
        # Create and run the crew
        result = StockPicker().crew().kickoff(inputs=crew_inputs)
        
        # Print the result
        print("\n\n=== FINAL DECISION ===\n\n")
        print(result.raw)
        
        logger.info("Stock picker analysis completed successfully")
        
    except Exception as e:
        logger.error(f"Error running stock picker: {e}")
        raise

def main():
    """Main entry point with command line argument support."""
    # Set up logging first
    setup_logging()
    logger = logging.getLogger(__name__)
    
    parser = argparse.ArgumentParser(description='Stock Picker - AI-powered stock analysis')
    parser.add_argument('--sector', '-s', 
                       help='Sector to analyze (default: from environment or Technology)')
    parser.add_argument('--max-companies', '-m',
                       type=int,
                       help='Maximum number of companies to research (default: from environment or 3)')
    parser.add_argument('--research-depth', '-d',
                       choices=['basic', 'comprehensive', 'expert'],
                       help='Depth of research (default: from environment or comprehensive)')
    parser.add_argument('--verbose', '-v',
                       action='store_true',
                       help='Enable verbose logging')
    
    args = parser.parse_args()
    
    # Set log level based on verbosity
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
        logger.debug("Verbose logging enabled")
    
    try:
        # Prepare kwargs for run function
        kwargs = {}
        if args.max_companies:
            kwargs['max_companies'] = args.max_companies
        if args.research_depth:
            kwargs['research_depth'] = args.research_depth
        
        run(sector=args.sector, **kwargs)
        
    except KeyboardInterrupt:
        logger.info("Operation cancelled by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
