#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from stockpicker.crew import Stockpicker

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Run the crew.
    """
    inputs = {
        'sector': 'AI'
    }
    result=Stockpicker().crew().kickoff(inputs=inputs)
    print(result.raw)

if __name__=="__main__":
    run()
   