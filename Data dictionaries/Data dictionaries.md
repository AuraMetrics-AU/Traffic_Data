# Data dictionaries — Crash data from Queensland roads

Field definitions published by the Queensland Government for the six source CSVs in the project root. Retrieved on 29 November 2026 from the Open Data Portal datastore (field `info`) of the dataset [Crash data from Queensland roads](https://www.data.qld.gov.au/dataset/crash-data-from-queensland-roads), version `rqC46393- November 2026`, data last updated 2026-11-17. Licence: Creative Commons Attribution 4.0.

The column order matches the local CSVs. `_id` is the portal row number and has no published definition. Portal types are the datastore storage types (most fields are stored as text). The per-dataset CSV files in this folder hold the same content.

## Contents

- [Road crash locations](#road-crash-locations)
- [Road casualties](#road-casualties)
- [Driver demographics](#driver-demographics)
- [Seatbelt restraints and helmet use](#seatbelt-restraints-and-helmet-use)
- [Vehicle types](#vehicle-types)
- [Factors in road crashes](#factors-in-road-crashes)
- [Publisher notes on the dataset](#publisher-notes-on-the-dataset)

---

## Road crash locations

Source file `Road crash locations.csv` · [portal resource](https://www.data.qld.gov.au/dataset/crash-data-from-queensland-roads/resource/e88943c0-5968-4972-a15f-38e120d72ec0) · resource updated 2026-11-17 · 53 columns

Crash locations Location and characteristics of crashes within Queensland for all reported Road Traffic Crashes 1 January 2001 to: • 31 December 2025 for fatal and non-fatal crashes, • 31 December 2010 for property damage only crashes

| Column | Label | Definition |
|---|---|---|
| `_id` |  | — |
| `Crash_Ref_Number` | Crash Reference Number | Unique identifier for each crash incident. Deidentified and may not be persistent between releases. First 4 digits currently identify the year of the crash |
| `Crash_Severity` | Crash Severity | Crash severity is categorised into five levels: Fatal, Hospitalisation, Medical Treatment, Minor Injury and Property damage only. It is based on the maximum severity of all units involved in the crash. |
| `Crash_Year` | Crash Year | Year in which the crash occurred. |
| `Crash_Month` | Crash Month | Month in which the crash occurred. |
| `Crash_Day_Of_Week` | Crash Day Of Week | Day of the week when the crash occurred. |
| `Crash_Hour` | Crash Hour | Hour (0 to 23) during which the crash occurred. |
| `Crash_Nature` | Crash Nature | Nature of the initial event (Head-on, hit pedestrian, and so on) |
| `Crash_Type` | Crash Type | Logical grouping of crash natures. |
| `Crash_Longitude` | Crash Longitude | Longitude coordinate where the crash occurred (GDA2020) |
| `Crash_Latitude` | Crash Latitude | Latitude coordinate where the crash occurred (GDA2020) |
| `Crash_Street` | Crash Street | Name of the street where the initial crash event occurred. |
| `Crash_Street_Intersecting` | Crash Street Intersecting | Name of the first alphabetically listed intersecting street where the crash occurred (if applicable) |
| `State_Road_Name` | State Road Name | State-controlled road name of the street where the crash occurred. (Name may differ from any local road name applied to the road section) |
| `Loc_Suburb` | Location Suburb | Suburb where the crash occurred. |
| `Loc_Local_Government_Area` | Location Local Government Area | Local government area where the crash occurred. |
| `Loc_Post_Code` | Location Post Code | Postal code where the crash occurred. |
| `Loc_Police_Division` | Location Police Division | Queensland Police Service (QPS) division where the crash occurred. |
| `Loc_Police_District` | Location Police District | Queensland Police Service (QPS) district where the crash occurred. |
| `Loc_Police_Region` | Location Police Region | Queensland Police Service (QPS) region where the crash occurred. |
| `Loc_Queensland_Transport_Region` | Location Queensland Transport Region | Department of Transport and Main Roads (DTMR) Customer Services Branch (CSB) region where the crash occurred. |
| `Loc_Main_Roads_Region` | Location Main Roads Region | Department of Transport and Main Roads (DTMR) Program Deliver and Operations (PDO) region where the crash occurred. |
| `Loc_ABS_Statistical_Area_2` | Location ABS Statistical Area 2 | Australian Bureau of Statistics (ABS) Statistical Area Level 2 (SA2) where the crash occurred. |
| `Loc_ABS_Statistical_Area_3` | Location ABS Statistical Area 3 | Australian Bureau of Statistics (ABS) Statistical Area Level 3 (SA3) where the crash occurred. |
| `Loc_ABS_Statistical_Area_4` | Location ABS Statistical Area 4 | Australian Bureau of Statistics (ABS) Statistical Area Level 4 (SA4) where the crash occurred. |
| `Loc_ABS_Remoteness` | Location ABS Remoteness | Australian Bureau of Statistics (ABS) Remoteness classification where the crash occurred. |
| `Loc_State_Electorate` | Location State Electorate | State electoral division where the crash occurred. |
| `Loc_Federal_Electorate` | Location Federal Electorate | Federal electoral division where the crash occurred. |
| `Crash_Controlling_Authority` | Crash Controlling Authority | The level of government responsible for maintenance and administration of the road where the crash occurred. |
| `Crash_Roadway_Feature` | Crash Roadway Feature | Features of the roadway where the crash occurred (e.g., bridge, intersection, median etc.). |
| `Crash_Traffic_Control` | Crash Traffic Control | The method used (if any) to direct traffic at the time and location of the crash. |
| `Crash_Speed_Limit` | Crash Speed Limit | Speed limit where the crash occurred. (km/h) |
| `Crash_Road_Surface_Condition` | Crash Road Surface Condition | Condition of the road surface at the time of the crash (e.g., sealed, unsealed, sealed-wet etc.). |
| `Crash_Atmospheric_Condition` | Crash Atmospheric Condition | Weather conditions at the time of the crash (e.g., fog, dust, rain, hail etc.). |
| `Crash_Lighting_Condition` | Crash Lighting Condition | Lighting conditions at the time of the crash (e.g., daylight, darkness, dawn/dusk etc.). |
| `Crash_Road_Horiz_Align` | Crash Road Horizontal Alignment | Horizontal alignment of the road (e.g., straight, curved etc.). |
| `Crash_Road_Vert_Align` | Crash Road Vertical Alignment | Vertical alignment of the road (e.g., level, crest, grade, dip). |
| `Crash_DCA_Code` | Crash DCA Code | DCA describes the movement and actions of the units involved in the crash [ARRB Technical Manual ATM 29 (Andreassen, 1991 and Andreassen, 1992)], DCA stands for "Definition for Coding Accident" |
| `Crash_DCA_Description` | Crash DCA Description | The definition of the crash that matches the DCA code |
| `Crash_DCA_Group_Description` | Crash DCA Group Description | A grouping of similar crash definitions based on their DCA coding |
| `DCA_Key_Approach_Dir` | DCA Key Approach Direction | Compass direction defining the movement of the Key Unit in a crash for DCA coding. |
| `Count_Casualty_Fatality` | Count Casualty Fatality | The number of fatalities for all road users involved in a crash. This includes any road users that died within 30 days of the crash as a result of injuries received in the crash. |
| `Count_Casualty_Hospitalised` | Count Casualty Hospitalised | The total number of human road users that were sent to Hospital from a crash. |
| `Count_Casualty_MedicallyTreated` | Count Casualty Medically Treated | The number of road users that received medical treatment as a result of the crash. |
| `Count_Casualty_MinorInjury` | Count Casualty Minor Injury | The number of road users who received minor injuries as a result of the crash. |
| `Count_Casualty_Total` | Count Casualty Total | The number of road users that were either killed or injured as a result of the crash. |
| `Count_Unit_Car` | Count Unit Car | Number of cars\utilities involved in the crash. |
| `Count_Unit_Motorcycle_Moped` | Count Unit Motorcycle Moped | Number of motorcycle\mopeds involved in the crash. |
| `Count_Unit_Truck` | Count Unit Truck | Number of trucks involved in the crash. |
| `Count_Unit_Bus` | Count Unit Bus | Number of buses involved in the crash. |
| `Count_Unit_Bicycle` | Count Unit Bicycle | Number of bicycles involved in the crash. |
| `Count_Unit_Pedestrian` | Count Unit Pedestrian | Number of pedestrians involved in the crash. |
| `Count_Unit_Other` | Count Unit Other | Number of other types of vehicles involved in the crash. (This can include animals under human control, trains and so on) |

---

## Road casualties

Source file `Road casualties.csv` · [portal resource](https://www.data.qld.gov.au/dataset/crash-data-from-queensland-roads/resource/3fc53539-d529-4c1d-85f8-6c92d9e06fc8) · resource updated 2026-11-17 · 8 columns

Road Casualties Characteristics of casualties as a result of crashes within Queensland for all reported Road Traffic Crashes 1 January 2001 to 31 December 2025.

| Column | Label | Definition |
|---|---|---|
| `_id` |  | — |
| `Crash_Year` | Crash Year | Year in which the crashes occurred. |
| `Crash_Police_Region` | Crash Police Region | Queensland Police Service (QPS) region where the crashes occurred. |
| `Casualty_Severity` | Casualty Severity | The severity of the injuries as a result of the crash. |
| `Casualty_AgeGroup` | Casualty Age Group | Age group (years) of the casualties injured as a result of the crashes at the time of the crash. |
| `Casualty_Gender` | Casualty Gender | Gender of the casualties injured as a result of crashes. |
| `Casualty_RoadUserType` | Casualty Road User Type | The role of the road user in the crash, defined by their control of any vehicles in the crash (Driver, passenger), the vehicle involved (Driver, Rider) and the nature of the crash (Pedestrian) |
| `Casualty_Count` | Casualty Count | The number of road users that were either killed or injured as a result of the crashes. |

---

## Driver demographics

Source file `Driver demographics.csv` · [portal resource](https://www.data.qld.gov.au/dataset/crash-data-from-queensland-roads/resource/dd13a889-2a48-4b91-8c64-59f824ed3d2c) · resource updated 2026-11-17 · 17 columns

Driver Demographics Driver involvement in crashes within Queensland for all reported Road Traffic Crashes 1 January 2001 to: • 31 December 2025 for fatal and non-fatal crashes, • 31 December 2010 for property damage only crashes

| Column | Label | Definition |
|---|---|---|
| `_id` |  | — |
| `Crash_Year` | Crash Year | The year in which the crashes occurred. |
| `Crash_Police_Region` | Crash Police Region | Queensland Police Service (QPS) region where the crashes occurred. |
| `Crash_Severity` | Crash Severity | Crash severity is categorised into five levels: Fatal, Hospitalisation, Medical Treatment, Minor Injury and Property damage only. It is based on the maximum severity of all casualties involved in the crash. |
| `Involving_Male_Driver` | Involving Male Driver | Indicator if the crash involved male motor-vehicle drivers in any of the units in the crash. (Not necessarily the at fault or primary unit in a crash) |
| `Involving_Female_Driver` | Involving Female Driver | Indicator if the crash involved female motor-vehicle drivers in any of the units in the crash. (Not necessarily the at fault or primary unit in a crash) |
| `Involving_Young_Driver_16-24` | Involving Young Driver 16-24 | Indicator if the crash involved young adult (16-24 years) motor-vehicle drivers in any of the units in the crash. (Not necessarily the at fault or primary unit in a crash) |
| `Involving_Senior_Driver_60plus` | Involving Senior Driver 60plus | Indicator if the crash involved senior adult (60+ years) motor-vehicle driversin any of the units in the crash. (Not necessarily the at fault or primary unit in a crash). |
| `Involving_Provisional_Driver` | Involving Provisional Driver | Indicator if the crash involved provisional licensed motor-vehicle drivers in any of the units in the crash. (Not necessarily the at fault or primary unit in a crash). |
| `Involving_Overseas_Licensed_Driver` | Involving Overseas Licensed Driver | Indicator if the crash involved drivers licensed overseas in any of the units in the crash. (Not necessarily the at fault or primary unit in a crash). |
| `Involving_Unlicensed_Driver` | Involving Unlicensed Driver | Indicator if the crash involved unlicenced motor-vehicle drivers in any of the units in the crash. (Not necessarily the at fault or primary unit in a crash). |
| `Count_Crashes` | Count Crashes | Number of crashes. |
| `Count_Casualty_Fatality` | Fatalities | The number of fatalities for all road users involved in a crash. This includes any road users that died within 30 days of the crash as a result of injuries received in the crashes. |
| `Count_Casualty_Hospitalised` | Hospitalised Casualties | The number of road users that were sent to hospital as a result of the crashes. |
| `Count_Casualty_MedicallyTreated` | Medically Treated Casualties | The number of road users that received medical treatment as a result of the crashes. |
| `Count_Casualty_MinorInjury` | Minor Injuries | The number of road users who received minor injuries as a result of the crashes. |
| `Count_Casualty_All` | Total Casualties | The number of road users that were either killed or injured as a result of the crashes. |

---

## Seatbelt restraints and helmet use

Source file `Seatbelt restraints and helmet use.csv` · [portal resource](https://www.data.qld.gov.au/dataset/crash-data-from-queensland-roads/resource/177dc50c-0cf7-46ba-8a69-99695aeaa46a) · resource updated 2026-11-17 · 9 columns

Seatbelt restraints and helmet use Restraint use of vehicle occupant casualties, and helmet use of motorcycle riders/pillion casualties and bicycle rider/pillion casualties as a result of crashes within Queensland for all reported Road Traffic Crashes 1 January 2001 to 31 December 2025.

| Column | Label | Definition |
|---|---|---|
| `_id` |  | — |
| `Crash_Year` | Crash Year | The year in which the crashes occurred. |
| `Crash_PoliceRegion` | Crash Police Region | Queensland Police Service (QPS) region where the crashes occurred. |
| `Casualty_Severity` | Casualty Severity | Severity of the casualties. |
| `Casualty_AgeGroup` | Casualty Age Group | Age group of the casualties. |
| `Casualty_Gender` | Casualty Gender | Gender of the casualties injured as a result of crashes. |
| `Casualty_Road_User_Type` | Casualty Road User Type | Road user type of the casualties injured in the crashes (e.g., driver, passenger etc.). |
| `Casualty_Restraint_Helmet_Use` | Casualty Restraint Helmet Use | Indicator if casualties were using restraint or helmet. |
| `Casualty_Count` | Casualty Count | Total number of casualties. Does not include any uninjured road users. |

---

## Vehicle types

Source file `Vehicle types.csv` · [portal resource](https://www.data.qld.gov.au/dataset/crash-data-from-queensland-roads/resource/f999155b-37f7-48aa-b5dd-644838130b0b) · resource updated 2026-04-24 · 13 columns

Vehicle types Vehicle involvement in crashes within Queensland for all reported Road Traffic Crashes 1 January 2001 to: • 31 December 2025 for fatal and non-fatal crashes, • 31 December 2010 for property damage only crashes

| Column | Label | Definition |
|---|---|---|
| `_id` |  | — |
| `Crash_Year` | Crash Year | The year in which the crashes occurred. |
| `Crash_Police_Region` | Crash Police Region | Queensland Police Service (QPS) region where the crashes occurred. |
| `Crash_Severity` | Crash Severity | Crash severity is categorised into five levels: Fatal, Hospitalisation, Medical Treatment, Minor Injury and Property damage only. It is based on the maximum severity of all units involved in the crash. |
| `Involving_Motorcycle_Moped` | Involving Motorcycle Moped | Indicator if any of the units involved the crashes were motorcycles or mopeds. |
| `Involving_Truck` | Involving Truck | Indicator if any of the units involved the crashes were Trucks. |
| `Involving_Bus` | Involving Bus | Indicator if any of the units involved the crashes were buses or coaches. |
| `Count_Crashes` | Crash Count | Total number of crashes. |
| `Count_Casualty_Fatality` | Fatalities | The number of fatalities for all road users involved in a crash. This includes any road users that died within 30 days of the crash as a result of injuries received in the crashes. |
| `Count_Casualty_Hospitalised` | Hospitalised Casualties | The number of road users that were sent to hospital as a result of the crashes. |
| `Count_Casualty_MedicallyTreated` | Medically Treated Casualties | Number of individuals medically treated (without hospitalisation) as a result of the crashes. |
| `Count_Casualty_MinorInjury` | Minor Injuries | Number of individuals with minor injuries from crashes. |
| `Count_Casualty_All` | Total Casualties | The number of road users that were either killed or injured as a result of the crashes. |

---

## Factors in road crashes

Source file `Factors in road crashes.csv` · [portal resource](https://www.data.qld.gov.au/dataset/crash-data-from-queensland-roads/resource/18ee2911-992f-40ed-b6ae-e756859786e6) · resource updated 2026-11-17 · 14 columns

Factors in road crashes Alcohol, speed, fatigue and defective vehicle involvement in crashes within Queensland for all reported Road Traffic Crashes, 1 January 2001 to: • 31 December 2025 for fatal and non-fatal crashes, • 31 December 2010 for property damage only crashes

| Column | Label | Definition |
|---|---|---|
| `_id` |  | — |
| `Crash_Year` | Crash Year | The year in which the crashes occurred. |
| `Crash_Police_Region` | Crash Police Region | Queensland Police Service (QPS) region where the crashes occurred. |
| `Crash_Severity` | Crash Severity | Crash severity is categorised into five levels: Fatal, Hospitalisation, Medical Treatment, Minor Injury and Property damage only. It is based on the maximum severity of all units involved in the crash. |
| `Involving_Drink_Driving` | Involving Drink Driving | Indicator if drink driving was a reported condition for any of the controlling road users in the crash. |
| `Involving_Driver_Speed` | Involving Driver Speed | Indicator if speeding was a reported condition for any of the units in the crash. |
| `Involving_Fatigued_Driver` | Involving Fatigued Driver | Indicator if fatigue was a reported condition for any of the controlling road users in the crash. |
| `Involving_Defective_Vehicle` | Involving Defective Vehicle | Indicator if vehicle defects were a reported condition for any of the units in the crash. |
| `Count_Crashes` | Count Crashes | Total number of crashes. |
| `Count_Fatality` | Fatalities | Number of fatalities resulting from the crashes. |
| `Count_Hospitalised` | Hospitalised Casualties | Number of individuals hospitalised resulting from the crashes. |
| `Count_Medically_Treated` | Medically Treated Casualties | Number of individuals medically treated (without hospitalisation) as a result of the crashes. |
| `Count_Minor_Injury` | Minor Injuries | Number of individuals with minor injuries from crashes. |
| `Count_All_Casualties` | Total Casualties | The number of road users that were either killed or injured as a result of the crashes. |

---

## Publisher notes on the dataset

Copied verbatim from the dataset page.

```text
Overview:
Information on location and characteristics of casualty crashes in Queensland for all reported Road Traffic Crashes that occurred from 1 January 2001 to 31 December 2025. 

Fatal, Hospitalisation, Medical treatment and Minor injury:
This dataset contains information on crashes reported to the police which resulted from the movement of at least 1 road vehicle on a road or road related area. Crashes listed in this resource have occurred on a public road and meet one of the following criteria:
•	a person is killed or injured, or
•	at least 1 vehicle was towed away, or
•	the value of the property damage meets the appropriate criteria listed below.

Property damage:
1.	$2500 or more damage to property other than vehicles (after 1 December 1999)
2.	$2500 or more damage to vehicle and/or other property (after 1 December 1991 and before 1 December 1999)
3.	value of property damage is greater than $1000 (before December 1991).

Please note:
•	This data has been extracted from the Queensland RoadCrash database.
•	Information held in the RoadCrash database on events occurring within the last 12 months is considered preliminary as investigations into crashes can take up to 1 year to finalise.
•	Property damage only crashes ceased to be reported/recorded by Queensland Police Service after 31 December 2010.
•	These crash location coordinates reference the current Australian geodetic datum is GDA2020 (previously it was GDA94).


Reportable data status
The Department of Transport and Main Roads (TMR) is able to provide full characteristics and details (including contributing factors) of Queensland crash data for:
•	Fatal crashes to 30 June 2026.
•	Non-fatal casualty crashes to 31 January 2026.
```
