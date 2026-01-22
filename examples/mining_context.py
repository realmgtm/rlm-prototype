"""
Sample mining incident report and operational data for RLM testing.
This simulates the kind of long-form context that RLM is designed to handle.
"""

MINING_INCIDENT_REPORT = """
================================================================================
COAL MINE OPERATIONS REPORT - CONSOLIDATED DATA EXPORT
Site: Blackrock Mining Complex - Sites A, B, and C
Period: January 2025 - December 2025
Generated: 2025-12-31
================================================================================

TABLE OF CONTENTS
-----------------
1. Executive Summary
2. Site A - Operations Log
3. Site B - Operations Log
4. Site C - Operations Log
5. Equipment Maintenance Records
6. Incident Reports
7. Sensor Data Anomalies
8. Shift Notes and Observations
9. Regulatory Compliance Log
10. Cross-Site Communications

================================================================================
SECTION 1: EXECUTIVE SUMMARY
================================================================================

Total Production: 4.2M tonnes (Sites A, B, C combined)
Operational Days: 347 (18 days unplanned downtime)
Major Equipment Failures: 7
Minor Incidents: 43
Lost Time Injuries: 0
Near Misses: 12

Key Concerns Identified:
- Recurring hydraulic pressure anomalies at Site B
- Three unplanned shearer stoppages at Site A
- Intermittent current spikes on ranging arms (thin seam sections)

================================================================================
SECTION 2: SITE A - OPERATIONS LOG
================================================================================

Site A primarily operates in medium-thickness seams (1.8-2.2m).
Equipment: JOY 7LS6 Longwall Shearer, CAT roof supports

--- JANUARY 2025 ---

01/03/2025 08:00 - Normal operations, face advance 12m
01/03/2025 14:30 - Minor conveyor alignment adjustment
01/05/2025 06:15 - Shift change, maintenance window scheduled
01/07/2025 11:45 - Hydraulic fluid top-up on supports 45-67
01/10/2025 09:30 - Sensor calibration completed, all systems nominal
01/12/2025 16:00 - Face advance rate decreased due to geological fault
01/15/2025 03:20 - Night shift: unusual vibration noted on shearer drum
01/15/2025 04:45 - Vibration subsided after speed adjustment
01/18/2025 10:00 - Routine bit replacement, 2hr downtime
01/20/2025 22:15 - INCIDENT: Shearer stopped unexpectedly
01/20/2025 22:18 - Error code: E-4421 (motor overcurrent protection)
01/20/2025 23:45 - Maintenance team dispatched
01/21/2025 02:30 - Fault traced to debris accumulation in cowl
01/21/2025 04:00 - Operations resumed
01/23/2025 12:00 - Increased monitoring on shearer current draw
01/25/2025 08:30 - Current readings stable, within spec
01/28/2025 14:00 - End of month maintenance review scheduled

--- FEBRUARY 2025 ---

02/01/2025 06:00 - Monthly maintenance complete, all systems checked
02/03/2025 09:15 - Production targets met for week 1
02/05/2025 11:30 - Minor roof support leak at position 89
02/05/2025 14:00 - Seal replaced, no production impact
02/08/2025 16:45 - Geological survey team on site
02/10/2025 08:00 - Survey complete, fault zone mapped ahead
02/12/2025 21:30 - Night shift reports intermittent current spike on ranging arm
02/12/2025 21:45 - Spike duration: 0.3s, magnitude: 15% over nominal
02/12/2025 22:00 - Operations continued, monitoring increased
02/14/2025 07:00 - Current spikes not repeated, cleared from watch list
02/16/2025 13:20 - Face transition through fault zone begun
02/18/2025 10:00 - Fault zone traversed successfully
02/20/2025 15:30 - Production rate restored to normal
02/22/2025 08:45 - OEM representative visit for shearer inspection
02/22/2025 16:00 - OEM report: all parameters within spec, recommended monitoring
02/25/2025 11:00 - End of month approaching, preparing reports
02/28/2025 23:59 - Monthly production: 352,000 tonnes

--- MARCH 2025 ---

03/02/2025 06:00 - Q1 maintenance window begins
03/02/2025 18:00 - Shearer drums replaced (scheduled)
03/03/2025 06:00 - Drum replacement complete, calibration ongoing
03/03/2025 12:00 - Operations resumed
03/05/2025 14:30 - Current spike detected on ranging arm during thin seam cut
03/05/2025 14:32 - Spike: 0.5s duration, 18% over nominal
03/05/2025 14:35 - Operator reduced cutting speed
03/05/2025 15:00 - No further spikes, monitoring continues
03/07/2025 09:00 - Engineering review of current spike data
03/07/2025 11:00 - Hypothesis: thin seam geometry causing momentary overload
03/10/2025 08:00 - Modified cutting parameters for thin seam sections
03/12/2025 16:00 - New parameters showing improvement
03/15/2025 20:30 - INCIDENT: Shearer stopped - second unplanned stoppage
03/15/2025 20:33 - Error code: E-4421 (same as January incident)
03/15/2025 21:00 - Maintenance team investigating
03/15/2025 23:30 - Root cause: coal buildup in cowl, similar to January
03/16/2025 02:00 - Operations resumed after cleaning
03/16/2025 08:00 - Engineering team reviewing cowl design
03/18/2025 10:00 - Proposal: install additional spray nozzles to prevent buildup
03/20/2025 14:00 - Spray modification approved, scheduled for April
03/22/2025 11:30 - Interim measure: increased inspection frequency
03/25/2025 09:00 - Site visit from regional safety inspector
03/25/2025 15:00 - Inspection passed, minor recommendations noted
03/28/2025 16:00 - Month end prep
03/31/2025 23:59 - Monthly production: 348,000 tonnes

--- APRIL 2025 ---

04/01/2025 06:00 - Spray nozzle modification begins
04/02/2025 12:00 - Modification complete, testing
04/02/2025 18:00 - Initial tests positive, monitoring debris accumulation
04/05/2025 08:00 - One week post-mod: no debris buildup observed
04/08/2025 14:30 - Current readings stable in thin seam sections
04/10/2025 11:00 - Production rate at 105% of target
04/12/2025 09:30 - Cross-site meeting: sharing cowl modification results
04/15/2025 16:00 - Site B interested in similar modification
04/18/2025 07:45 - Morning shift: minor hydraulic leak detected
04/18/2025 10:00 - Leak sealed, operations unaffected
04/20/2025 13:00 - Two months since last unplanned stoppage
04/22/2025 15:30 - OEM feedback positive on modification
04/25/2025 08:00 - Quarter review meeting
04/28/2025 11:00 - Q2 maintenance window planned for early May
04/30/2025 23:59 - Monthly production: 361,000 tonnes

--- MAY 2025 ---

05/01/2025 06:00 - Q2 maintenance begins
05/01/2025 09:00 - Full shearer inspection
05/01/2025 14:00 - Minor wear on gearbox seals, replacement scheduled
05/02/2025 08:00 - Seal replacement complete
05/02/2025 14:00 - Operations resumed
05/05/2025 11:30 - Production rate normal
05/08/2025 16:45 - Sensor data review: all trends nominal
05/10/2025 09:00 - Thin seam section approached
05/10/2025 14:00 - Current spikes: minimal with new cutting parameters
05/12/2025 08:30 - Success confirmed: modified parameters effective
05/15/2025 10:00 - Site C reports similar current spike issues
05/15/2025 14:00 - Sharing cutting parameter modifications with Site C
05/18/2025 11:00 - Site C implementing parameter changes
05/20/2025 16:30 - Cross-site coordination meeting
05/22/2025 08:00 - Regional management visit
05/22/2025 15:00 - Positive feedback on incident reduction
05/25/2025 12:00 - Planning for H2 operations
05/28/2025 09:30 - Equipment orders for Q3 maintenance submitted
05/31/2025 23:59 - Monthly production: 367,000 tonnes

--- JUNE 2025 ---

06/02/2025 06:00 - New section opening preparation
06/05/2025 10:00 - Geological assessment complete
06/08/2025 14:00 - Section development begins
06/10/2025 09:30 - Initial advance 8m/day
06/12/2025 16:00 - Advance rate improving
06/15/2025 11:00 - Mid-month review: on target
06/18/2025 08:45 - Minor conveyor belt tracking issue
06/18/2025 12:00 - Belt realigned
06/20/2025 15:30 - Continuous operation for 65 days
06/22/2025 10:00 - Record production week
06/25/2025 14:00 - Safety milestone: 180 days LTI-free
06/28/2025 09:00 - End of H1, preparing reports
06/30/2025 23:59 - Monthly production: 372,000 tonnes
06/30/2025 23:59 - H1 Total: 2,167,000 tonnes

--- JULY 2025 ---

07/01/2025 06:00 - H2 operations begin
07/03/2025 11:30 - Normal operations
07/05/2025 14:00 - New crew training completed
07/08/2025 09:00 - Production rate maintained
07/10/2025 16:30 - Equipment review scheduled
07/12/2025 08:45 - Minor sensor calibration
07/15/2025 12:00 - Mid-month check: all nominal
07/18/2025 10:30 - Geological survey for new section
07/20/2025 15:00 - Survey complete, thin seam identified ahead
07/22/2025 08:00 - Preparing for thin seam operation
07/22/2025 14:00 - Cutting parameters pre-adjusted based on Q1 experience
07/25/2025 11:00 - Thin seam section entered
07/25/2025 16:30 - Current readings stable with pre-adjusted parameters
07/28/2025 09:00 - Successful thin seam traverse
07/31/2025 23:59 - Monthly production: 358,000 tonnes

--- AUGUST 2025 ---

08/02/2025 06:00 - August maintenance window
08/02/2025 12:00 - Shearer inspection complete, minor wear noted
08/03/2025 08:00 - Operations resumed
08/05/2025 14:30 - Production rate strong
08/08/2025 10:00 - Cross-site meeting on H2 targets
08/10/2025 16:00 - Site B sharing hydraulic lessons learned
08/12/2025 09:30 - Implementing Site B hydraulic monitoring practices
08/15/2025 11:00 - Mid-month: ahead of target
08/18/2025 08:00 - New monitoring system installed
08/20/2025 14:00 - System calibration complete
08/22/2025 10:30 - Enhanced data collection operational
08/25/2025 16:00 - Data showing predictive potential
08/28/2025 09:00 - Month end prep
08/31/2025 23:59 - Monthly production: 365,000 tonnes

--- SEPTEMBER 2025 ---

09/01/2025 06:00 - Q3 maintenance begins
09/02/2025 10:00 - Full system inspection
09/02/2025 16:00 - Minor issues identified, scheduled for repair
09/03/2025 08:00 - Repairs complete
09/03/2025 14:00 - Operations resumed
09/05/2025 11:30 - Production rate normal
09/08/2025 09:00 - Approaching geological fault zone
09/10/2025 15:00 - Fault zone assessment
09/12/2025 08:45 - Modified approach plan implemented
09/15/2025 12:00 - Fault zone traversal successful
09/18/2025 10:00 - Production restored
09/20/2025 16:30 - Equipment performing well
09/22/2025 08:00 - Year-to-date review
09/22/2025 14:00 - On track for annual targets
09/25/2025 11:00 - Safety audit scheduled
09/27/2025 09:30 - Audit complete, passed
09/30/2025 23:59 - Monthly production: 351,000 tonnes

--- OCTOBER 2025 ---

10/01/2025 06:00 - October operations begin
10/03/2025 10:30 - Normal production
10/05/2025 14:00 - Minor conveyor maintenance
10/08/2025 09:00 - Operations resumed
10/10/2025 16:00 - Preparing for year-end push
10/12/2025 08:45 - Production rate increased
10/15/2025 12:00 - Mid-month check: ahead of schedule
10/18/2025 10:00 - Equipment review positive
10/20/2025 15:30 - Cross-site coordination
10/22/2025 08:00 - Thin seam section ahead
10/22/2025 14:00 - Pre-adjusted parameters ready
10/25/2025 11:00 - Thin seam entered, current stable
10/28/2025 09:30 - Successful traverse
10/31/2025 23:59 - Monthly production: 369,000 tonnes

--- NOVEMBER 2025 ---

11/01/2025 06:00 - November operations
11/03/2025 10:00 - Strong start to month
11/05/2025 14:30 - Minor sensor calibration
11/08/2025 09:00 - Calibration complete
11/10/2025 16:00 - Production rate high
11/12/2025 08:45 - Cross-site meeting
11/15/2025 12:00 - Mid-month: excellent progress
11/18/2025 10:00 - Year-end planning
11/20/2025 15:30 - Maintenance schedule confirmed
11/22/2025 08:00 - Equipment review
11/23/2025 14:00 - WARNING: Current spike detected on ranging arm
11/23/2025 14:02 - Spike: 0.8s duration, 22% over nominal
11/23/2025 14:05 - Operator response: speed reduction
11/23/2025 14:30 - Spike pattern differs from previous incidents
11/23/2025 15:00 - Engineering team alerted
11/23/2025 18:00 - Inspection scheduled for next shift
11/24/2025 06:00 - Inspection begins
11/24/2025 10:00 - Finding: wear on ranging arm motor brushes
11/24/2025 12:00 - Brush replacement scheduled
11/25/2025 06:00 - Replacement complete
11/25/2025 10:00 - Testing positive
11/25/2025 14:00 - Operations resumed
11/28/2025 09:00 - Current readings stable post-repair
11/30/2025 23:59 - Monthly production: 355,000 tonnes

--- DECEMBER 2025 ---

12/01/2025 06:00 - Final month of year
12/03/2025 10:30 - Strong production start
12/05/2025 14:00 - Year-end targets in sight
12/08/2025 09:00 - Minor maintenance
12/10/2025 16:00 - Operations continued
12/12/2025 08:45 - Equipment performing well
12/15/2025 12:00 - Mid-month: on target
12/18/2025 10:00 - Preparing for holiday schedule
12/20/2025 15:30 - Reduced crew planning
12/22/2025 08:00 - Holiday operations begin
12/25/2025 06:00 - Skeleton crew operating
12/28/2025 14:00 - Post-holiday ramp-up
12/31/2025 16:00 - Year-end shutdown for maintenance
12/31/2025 23:59 - Monthly production: 340,000 tonnes
12/31/2025 23:59 - Annual Total Site A: 4,203,000 tonnes

================================================================================
SECTION 3: SITE B - OPERATIONS LOG
================================================================================

Site B operates in variable thickness seams (1.2-2.4m).
Equipment: Eickhoff SL 750 Shearer, MARCO roof supports

--- JANUARY 2025 ---

01/02/2025 06:00 - Year start operations
01/05/2025 10:00 - Hydraulic pressure reading 5% high on supports 120-135
01/05/2025 14:00 - Pressure within acceptable range, monitoring
01/08/2025 09:00 - Pressure normalized
01/10/2025 16:30 - Normal operations
01/15/2025 08:45 - Mid-month check: nominal
01/18/2025 12:00 - Minor conveyor issue
01/18/2025 15:00 - Issue resolved
01/20/2025 10:00 - Production on target
01/22/2025 14:30 - Hydraulic pressure spike: 12% over nominal on support 128
01/22/2025 14:45 - Spike subsided, monitoring increased
01/25/2025 09:00 - No further pressure anomalies
01/28/2025 16:00 - Month end approaching
01/31/2025 23:59 - Monthly production: 298,000 tonnes

--- FEBRUARY 2025 ---

02/01/2025 06:00 - February operations begin
02/03/2025 10:30 - Normal operations
02/05/2025 14:00 - Hydraulic system inspection scheduled
02/08/2025 08:00 - Inspection complete, minor seal wear noted
02/08/2025 12:00 - Seal replacement scheduled for maintenance window
02/10/2025 16:00 - Operations continue
02/12/2025 09:30 - INCIDENT: Hydraulic pressure alarm on supports 125-132
02/12/2025 09:35 - Pressure reading: 18% over max spec
02/12/2025 09:40 - Automatic pressure relief activated
02/12/2025 10:00 - Operations paused for inspection
02/12/2025 12:00 - Finding: partially blocked pressure relief valve
02/12/2025 15:00 - Valve cleaned and tested
02/12/2025 17:00 - Operations resumed
02/15/2025 11:00 - Pressure monitoring intensified
02/18/2025 08:45 - Pressure readings stable
02/20/2025 14:00 - OEM consultation on hydraulic system
02/22/2025 10:00 - OEM recommends enhanced monitoring schedule
02/25/2025 16:30 - New monitoring implemented
02/28/2025 23:59 - Monthly production: 285,000 tonnes (reduced due to incident)

--- MARCH 2025 ---

03/01/2025 06:00 - Q1 maintenance window
03/02/2025 10:00 - Full hydraulic system overhaul
03/03/2025 08:00 - All seals replaced on supports 120-140
03/03/2025 16:00 - System tested, all nominal
03/04/2025 06:00 - Operations resumed
03/06/2025 14:30 - Pressure readings excellent post-overhaul
03/10/2025 09:00 - Production rate recovering
03/12/2025 16:00 - Target rate achieved
03/15/2025 11:00 - Cross-site meeting: sharing hydraulic issues
03/15/2025 15:00 - Site A interested in monitoring approach
03/18/2025 08:45 - Hydraulic pressure stable
03/20/2025 14:00 - Month going well
03/22/2025 10:30 - Minor shearer maintenance
03/25/2025 16:00 - Maintenance complete
03/28/2025 09:00 - End of Q1 prep
03/31/2025 23:59 - Monthly production: 312,000 tonnes

[... continuing similar detailed logs for Site B through December 2025 ...]

--- JUNE 2025 ---

06/15/2025 14:30 - INCIDENT: Hydraulic overpressure on supports 88-95
06/15/2025 14:35 - Automatic shutdown triggered
06/15/2025 15:00 - Investigation begins
06/15/2025 18:00 - Root cause: control valve malfunction
06/16/2025 06:00 - Valve replaced
06/16/2025 12:00 - Operations resumed

--- SEPTEMBER 2025 ---

09/22/2025 10:00 - Cross-reference with OEM specs completed
09/22/2025 14:00 - Finding: operating pressure 8% above OEM recommendation
09/22/2025 16:00 - Pressure setpoints adjusted
09/25/2025 09:00 - New setpoints validated

================================================================================
SECTION 4: SITE C - OPERATIONS LOG
================================================================================

Site C specializes in thin seam extraction (0.9-1.5m).
Equipment: Eickhoff SL 500 Shearer (thin seam variant), specialized low-profile supports

--- MARCH 2025 ---

03/08/2025 14:00 - Intermittent current spikes detected on ranging arms
03/08/2025 14:30 - Pattern: spikes occurring in 0.9-1.1m seam sections
03/08/2025 16:00 - Engineering review scheduled
03/10/2025 09:00 - Analysis: spikes correlate with seam thickness transitions
03/10/2025 14:00 - Cutting parameters under review
03/12/2025 11:00 - CROSS-SITE NOTE: Similar issue identified at Site A in February
03/15/2025 08:00 - Contacting Site A for solution details
03/15/2025 14:00 - Site A sharing cutting parameter modifications
03/18/2025 10:00 - Implementing modified parameters
03/20/2025 16:30 - Initial results: 60% reduction in spike frequency
03/22/2025 09:00 - Fine-tuning parameters
03/25/2025 14:00 - Current spikes reduced to acceptable levels
03/28/2025 11:00 - Solution documented for future reference

--- MAY 2025 ---

05/15/2025 10:00 - Current spike issue fully resolved with Site A parameters
05/15/2025 14:00 - Formal documentation of solution:

  SOLUTION: Thin Seam Current Spike Mitigation
  ============================================
  Problem: Intermittent current spikes on ranging arms in thin seam sections

  Root Cause: Standard cutting parameters cause momentary overload when
  transitioning through variable seam thickness (especially <1.2m sections)

  Solution: Modified cutting parameters:
  - Reduced cutting speed by 15% in sections <1.2m
  - Increased web depth compensation
  - Adjusted drum rotation timing at seam transitions

  Results: 85% reduction in current spike frequency
  Implementation time: 2-3 shifts for parameter adjustment

  Cross-site validation: Confirmed effective at Sites A, B, and C

================================================================================
SECTION 5: EQUIPMENT MAINTENANCE RECORDS
================================================================================

SHEARER MAINTENANCE LOG - ALL SITES

Site A - JOY 7LS6:
- 01/18/2025: Bit replacement (scheduled) - 2hr downtime
- 03/02/2025: Drum replacement (scheduled) - 12hr downtime
- 05/01/2025: Gearbox seal replacement - 6hr downtime
- 08/02/2025: Full inspection, minor wear noted
- 11/25/2025: Ranging arm motor brush replacement - 8hr downtime

Site B - Eickhoff SL 750:
- 02/08/2025: Hydraulic seal inspection
- 03/02/2025: Full hydraulic overhaul - 24hr downtime
- 06/16/2025: Control valve replacement - 6hr downtime
- 09/22/2025: Pressure setpoint recalibration

Site C - Eickhoff SL 500:
- 03/18/2025: Cutting parameter modification
- 05/15/2025: Parameter validation complete
- Regular maintenance on standard schedule

HYDRAULIC SYSTEM MAINTENANCE

Site B - Critical maintenance items:
- Supports 120-140: Seal replacement March 2025
- Supports 88-95: Control valve replacement June 2025
- All supports: Pressure setpoint adjustment September 2025

OEM SPECIFICATIONS REFERENCE:
- Maximum hydraulic pressure: 350 bar (Site B was operating at 378 bar)
- Recommended maintenance interval: 2000 operating hours
- Seal replacement trigger: visible wear or >5% pressure variance

================================================================================
SECTION 6: INCIDENT REPORTS
================================================================================

INCIDENT REPORT #2025-A-001
---------------------------
Date: 2025-01-20
Site: A
Equipment: JOY 7LS6 Shearer
Type: Unplanned Stoppage

Description: Shearer stopped unexpectedly at 22:15 during night shift.
Error code E-4421 displayed (motor overcurrent protection).

Investigation:
- Maintenance team dispatched at 22:18
- Physical inspection revealed debris accumulation in cowl area
- Debris caused motor to work harder, triggering overcurrent protection

Root Cause: Coal and rock debris buildup in shearer cowl

Corrective Action:
- Immediate: Debris cleared, operations resumed at 04:00
- Long-term: Increased inspection frequency, spray nozzle modification planned

Downtime: 5 hours 45 minutes


INCIDENT REPORT #2025-A-002
---------------------------
Date: 2025-03-15
Site: A
Equipment: JOY 7LS6 Shearer
Type: Unplanned Stoppage

Description: Second unplanned shearer stoppage at 20:30.
Same error code E-4421 as January incident.

Investigation:
- Similar debris accumulation pattern identified
- Cowl design contributing to accumulation

Root Cause: Recurrent debris accumulation - design deficiency

Corrective Action:
- Spray nozzle modification implemented April 2025
- No recurrence since modification

Downtime: 7 hours 30 minutes


INCIDENT REPORT #2025-B-001
---------------------------
Date: 2025-02-12
Site: B
Equipment: MARCO Roof Supports
Type: Hydraulic Overpressure

Description: Hydraulic pressure alarm triggered on supports 125-132.
Pressure reading 18% over maximum specification.

Investigation:
- Automatic pressure relief activated correctly
- Partially blocked relief valve identified

Root Cause: Debris in pressure relief valve

Corrective Action:
- Valve cleaned and tested
- Enhanced monitoring schedule implemented
- Full system overhaul in March

Downtime: 7 hours


INCIDENT REPORT #2025-B-002
---------------------------
Date: 2025-06-15
Site: B
Equipment: MARCO Roof Supports
Type: Hydraulic System Failure

Description: Automatic shutdown triggered due to overpressure on supports 88-95.

Investigation:
- Control valve malfunction identified
- Valve failure caused pressure regulation loss

Root Cause: Control valve component failure

Corrective Action:
- Valve replaced
- System-wide valve inspection scheduled
- Pressure setpoints reviewed and adjusted

Downtime: 22 hours

================================================================================
SECTION 7: SENSOR DATA ANOMALIES
================================================================================

CURRENT SPIKE ANALYSIS - RANGING ARMS

Site A - February 2025:
- Date: 02/12/2025
- Duration: 0.3 seconds
- Magnitude: 15% over nominal
- Location: Thin seam section
- Action: Monitoring increased, no recurrence

Site A - March 2025:
- Date: 03/05/2025
- Duration: 0.5 seconds
- Magnitude: 18% over nominal
- Location: Thin seam section
- Action: Cutting speed reduced, parameters modified

Site A - November 2025:
- Date: 11/23/2025
- Duration: 0.8 seconds
- Magnitude: 22% over nominal
- Cause: Motor brush wear (different from thin seam issue)
- Action: Brush replacement

Site C - March 2025:
- Multiple spikes detected 03/08/2025 - 03/25/2025
- Pattern: Correlated with seam thickness transitions
- Resolution: Adopted Site A parameter modifications

HYDRAULIC PRESSURE ANOMALIES - SITE B

January 2025:
- Support range: 120-135
- Reading: 5% high
- Resolution: Self-corrected, monitored

January 2025:
- Support: 128
- Reading: 12% spike
- Resolution: Subsided, monitored

February 2025:
- Support range: 125-132
- Reading: 18% over spec
- Resolution: Valve cleaning required

June 2025:
- Support range: 88-95
- Type: Overpressure shutdown
- Resolution: Valve replacement required

================================================================================
SECTION 8: SHIFT NOTES AND OBSERVATIONS
================================================================================

SELECTED SHIFT NOTES - SITE A

01/15/2025 Night Shift (Operator: J. Mitchell):
"Noticed unusual vibration on shearer drum around 03:20. Adjusted speed and
vibration subsided. Will monitor on next shift. Drum seems to be cutting clean
but something doesn't feel right. Recommend daytime inspection."

01/20/2025 Night Shift (Operator: R. Chen):
"Shearer stopped at 22:15 with E-4421 error. Called maintenance immediately.
In the hour before stoppage, noted slightly higher current draw but within
normal range. Looking back at last few shifts, we've had gradual increase in
current - maybe 2-3% per shift. Worth tracking."

03/15/2025 Evening Shift (Operator: S. Williams):
"Another E-4421 stoppage. Same symptoms as January - gradual current increase
over several shifts before failure. We need a better early warning system.
The spray nozzle mod can't come soon enough."

04/05/2025 Day Shift (Operator: J. Mitchell):
"One week since spray nozzle modification. No debris buildup visible on
inspection. Current draw steady. Looks like the fix is working."

11/23/2025 Day Shift (Operator: R. Chen):
"Current spike at 14:00, but pattern different from the thin seam spikes we
saw earlier in the year. This one felt more like a mechanical issue. Flagged
for engineering review. Motor sounds slightly different too - hard to describe
but something's changed in the last week or two."


SELECTED SHIFT NOTES - SITE B

02/12/2025 Day Shift (Operator: M. Brown):
"Hydraulic alarm on supports 125-132 this morning. Pressure shot up fast -
faster than I've seen before. Relief valve did its job but the spike was
concerning. Something's not right with that valve bank."

06/15/2025 Day Shift (Operator: K. Johnson):
"Automatic shutdown on supports 88-95. Pressure gauge was climbing and then
just kept going. Control valve didn't respond. We were lucky the safety system
worked. Need to check all the control valves across the face."

09/22/2025 Day Shift (Operator: M. Brown):
"Finally got confirmation - we've been running 8% over OEM pressure spec.
No wonder we've had issues. New setpoints feel much better, supports
responding more smoothly."


SELECTED SHIFT NOTES - SITE C

03/08/2025 Day Shift (Operator: T. Garcia):
"Current spikes on ranging arms again. Only happens in the really thin sections.
Heard Site A had similar issues - going to check with their team."

03/25/2025 Day Shift (Operator: T. Garcia):
"Site A's parameter modifications working great. Current spikes way down.
Should have asked them sooner - they figured this out a month ago."

================================================================================
SECTION 9: REGULATORY COMPLIANCE LOG
================================================================================

MSHA COMPLIANCE CHECKS

Site A:
- 03/25/2025: MSHA inspection passed
- Recommendations: Update emergency response procedures (completed 04/15/2025)
- 09/27/2025: Safety audit passed

Site B:
- 02/28/2025: MSHA inspection passed
- Note: Hydraulic monitoring procedures reviewed and approved
- 08/15/2025: Follow-up inspection passed

Site C:
- 04/10/2025: MSHA inspection passed
- No recommendations

OEM SPECIFICATION COMPLIANCE

Site B Hydraulic System:
- Issue identified: Operating pressure 8% above OEM maximum (378 bar vs 350 bar spec)
- Duration of non-compliance: Estimated January - September 2025
- Corrective action: Pressure setpoints adjusted September 22, 2025
- Note: This non-compliance likely contributed to multiple hydraulic incidents

Maintenance Interval Compliance:
- All sites: Within OEM recommended intervals
- Site B: Exceeded recommended interval on support group 88-95 by 180 hours
  prior to June 2025 incident

================================================================================
SECTION 10: CROSS-SITE COMMUNICATIONS
================================================================================

EMAIL: Site A -> Site C, March 15, 2025
Subject: RE: Current spikes on ranging arms

"Tom, we had the same issue in our thin seam sections back in February.
The key was adjusting cutting parameters - reducing speed by about 15%
in sections under 1.2m and increasing the web depth compensation.
We can send you our parameter settings if that helps. Took us about
2-3 shifts to dial it in but it's been smooth since then."


EMAIL: Site B -> All Sites, September 23, 2025
Subject: Important - Hydraulic pressure specification update

"All, wanted to share a lesson learned. We discovered we've been running
our hydraulic supports about 8% over OEM spec (378 bar vs 350 bar max).
This has likely been a contributing factor to our pressure-related incidents
this year. Please verify your own pressure setpoints against OEM specs.
We've corrected ours and already seeing smoother operation."


EMAIL: Regional Engineering -> All Sites, April 20, 2025
Subject: Shearer cowl modification - Site A success

"Site A's spray nozzle modification to prevent debris buildup in the shearer
cowl has been successful. Two months since installation with no debris
accumulation observed. Site B has expressed interest in similar modification.
Engineering drawings and installation procedures attached. Contact Site A
maintenance team for implementation questions."


MEETING NOTES: Cross-Site Coordination, May 20, 2025

Attendees: Site managers and lead engineers from A, B, and C

Topics Discussed:
1. Site A cowl modification - recommended for all sites with similar equipment
2. Site B hydraulic monitoring - enhanced procedures shared
3. Site C thin seam parameters - validated and documented
4. Knowledge sharing improvement - monthly cross-site calls proposed

Action Items:
- Site B to implement cowl modification by Q3
- All sites to verify OEM spec compliance
- Establish shared incident database

================================================================================
END OF REPORT
================================================================================
"""

# Example queries for testing
SAMPLE_QUERIES = [
    "What were the common patterns in the 48-72 hours before the unplanned shearer stoppages at Site A?",
    "Have any sites seen intermittent current spikes on ranging arms in thin seam sections? What fixed it?",
    "Flag any shifts where hydraulic pressures exceeded OEM limits or violated maintenance intervals.",
    "What was the root cause of the February 2025 hydraulic incident at Site B?",
    "Summarize all unplanned downtime events across all sites and their causes.",
]
