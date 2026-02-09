#!/usr/bin/env python3
"""
Space Mission Log Analyzer
Finds the security code of the longest successful Mars mission
"""

import re
import sys

def parse_mission_line(line):
    """
    Parse a mission log line and extract relevant fields.
    Returns a dictionary with mission data or None if invalid.
    """
    # Skip comment lines and empty lines
    line = line.strip()
    if not line or line.startswith('#'):
        return None
    
    # Split by pipe character
    fields = [field.strip() for field in line.split('|')]
    
    # Ensure we have exactly 8 fields
    if len(fields) != 8:
        return None
    
    try:
        mission_data = {
            'date': fields[0],
            'mission_id': fields[1],
            'destination': fields[2],
            'status': fields[3],
            'crew_size': int(fields[4]),
            'duration': int(fields[5]),
            'success_rate': float(fields[6]),
            'security_code': fields[7]
        }
        return mission_data
    except (ValueError, IndexError):
        # Skip lines that don't parse correctly
        return None

def find_longest_mars_mission(log_file_path):
    """
    Analyze the log file and find the longest successful Mars mission.
    Returns the security code of that mission.
    """
    longest_mission = None
    max_duration = -1
    
    try:
        with open(log_file_path, 'r') as file:
            for line_number, line in enumerate(file, 1):
                mission = parse_mission_line(line)
                
                if mission is None:
                    continue
                
                # Check if mission meets criteria:
                # 1. Destination is Mars
                # 2. Status is Completed
                if (mission['destination'].lower() == 'mars' and 
                    mission['status'].lower() == 'completed'):
                    
                    # Check if this is the longest mission so far
                    if mission['duration'] > max_duration:
                        max_duration = mission['duration']
                        longest_mission = mission
                        print(f"Found Mars mission: {mission['mission_id']} - "
                              f"{mission['duration']} days")
        
        if longest_mission:
            print(f"\n{'='*60}")
            print(f"LONGEST SUCCESSFUL MARS MISSION FOUND:")
            print(f"{'='*60}")
            print(f"Mission ID:     {longest_mission['mission_id']}")
            print(f"Date:           {longest_mission['date']}")
            print(f"Duration:       {longest_mission['duration']} days")
            print(f"Crew Size:      {longest_mission['crew_size']}")
            print(f"Success Rate:   {longest_mission['success_rate']}%")
            print(f"Security Code:  {longest_mission['security_code']}")
            print(f"{'='*60}")
            return longest_mission['security_code']
        else:
            print("No completed Mars missions found in the log file.")
            return None
            
    except FileNotFoundError:
        print(f"Error: File '{log_file_path}' not found.")
        return None
    except Exception as e:
        print(f"Error reading file: {e}")
        return None

def main():
    """Main function to run the analyzer"""
    # Default file path
    log_file = 'space_missions.log'
    
    # Allow custom file path from command line
    if len(sys.argv) > 1:
        log_file = sys.argv[1]
    
    print(f"Analyzing space mission log: {log_file}")
    print(f"Looking for the longest successful Mars mission...\n")
    
    security_code = find_longest_mars_mission(log_file)
    
    if security_code:
        print(f"\n✓ ANSWER: {security_code}")
    else:
        print("\n✗ No answer found.")

if __name__ == "__main__":
    main()