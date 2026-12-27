---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 0
  name: Equinor Agentic Access
  operation_count: 161
  slug: equinor-agentic-access
  summary_line: 161 operations · 58 acting
api_count: 17
apis:
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: contract
  description: The Allowed Locations API from Equinor — 1 operation(s) for allowed locations.
  name: Equinor Allowed Locations API
  phrasing_intents:
  - id: getAllowedLocations
    intent: List locations a vendor is allowed to use
    question: Which weather locations are allowed for a given vendor?
  phrasing_ops: 1
  slug: equinor-allowed-locations-api
- baseURL: https://api.gateway.equinor.com/plant/ims-subscriptions
  baseurl_source: contract
  description: The Create API from Equinor — 1 operation(s) for create.
  name: Equinor Create API
  phrasing_intents:
  - id: GetOrAddSubscriptions
    intent: Create or get subscriptions to IMS data
    question: How do I subscribe plant IMS data to Omnia TSDB?
  phrasing_ops: 1
  slug: equinor-create-api
- baseURL: https://api.gateway.equinor.com/plant/timeseries
  baseurl_source: contract
  description: The Data API from Equinor — 5 operation(s) for data.
  name: Equinor Data API
  phrasing_intents:
  - id: writeData
    intent: Add or update datapoints for a timeseries
    question: How do I write new data points into a timeseries?
  - id: deleteData
    intent: Delete datapoints from a timeseries
    question: How do I remove data points from a timeseries within a time window?
  - id: GetData
    intent: Get raw datapoints for a timeseries
    question: How do I pull raw data points for a timeseries over a time window?
  - id: writeMultipleData
    intent: Add or update datapoints across several timeseries
    question: Can I write data points into several timeseries in one request?
  - id: GetAggregatedData
    intent: Get aggregated datapoints for a timeseries
    question: How do I get average or sum values for a timeseries over a time window?
  - id: GetFirst
    intent: Get the first datapoint of a timeseries
    question: What is the first data point recorded for a timeseries?
  - id: GetLatest
    intent: Get the last datapoint of a timeseries
    question: What is the most recent data point for a timeseries?
  phrasing_ops: 7
  slug: equinor-data-api
- baseURL: https://api.gateway.equinor.com/iiot/ae
  baseurl_source: declared
  description: The Events API from Equinor — 2 operation(s) for events.
  name: Equinor Events API
  phrasing_intents:
  - id: GetEvents
    intent: List events at a facility
    question: How do I list all alarms and events at a facility?
  - id: GetCounts
    intent: Count events by priority at a facility
    question: How many events of each priority have been raised at a facility?
  phrasing_ops: 2
  slug: equinor-events-api
- baseURL: https://api.gateway.equinor.com/plant/timeseries
  baseurl_source: contract
  description: The Facility API from Equinor — 2 operation(s) for facility.
  name: Equinor Facility API
  phrasing_intents:
  - id: GetAllFacilities
    intent: List all facilities
    question: Which facilities are available in the facility counter list?
  - id: getFacilityByName
    intent: Get a facility by name
    question: How do I look up one facility by its name?
  phrasing_ops: 2
  slug: equinor-facility-api
- baseURL: https://api.gateway.equinor.com/plant/timeseries
  baseurl_source: contract
  description: The Getoradd API from Equinor — 1 operation(s) for getoradd.
  name: Equinor Getoradd API
  phrasing_intents:
  - id: GetOrAddTimeseries
    intent: Get or create timeseries metadata
    question: How do I get a timeseries by name, or create it if it doesn't exist?
  phrasing_ops: 1
  slug: equinor-getoradd-api
- baseURL: https://api.gateway.equinor.com/plant/timeseries
  baseurl_source: contract
  description: The History API from Equinor — 2 operation(s) for history.
  name: Equinor History API
  phrasing_intents:
  - id: HistoryTimeseries
    intent: Get the history of a timeseries
    question: How do I see the history of a single timeseries?
  - id: HistoryAllTimeseries
    intent: Get timeseries history for a facility
    question: Which timeseries changed at a facility between two dates?
  phrasing_ops: 2
  slug: equinor-history-api
- baseURL: https://api.gateway.equinor.com/plant/ims-subscriptions
  baseurl_source: contract
  description: The IMS Export Subscriptions API API from Equinor — 2 operation(s) for ims export subscriptions api.
  name: Equinor IMS Export Subscriptions API
  phrasing_intents:
  - id: CreateSubscription
    intent: Create an IMS export subscription
    question: How do I export data from an IMS system to Omnia?
  - id: ListSubscriptions
    intent: List IMS export subscriptions
    question: Which IMS systems are exporting data to Omnia?
  - id: ListSubscriptionsBySystem
    intent: List subscriptions on an IMS system
    question: What subscriptions exist on a specific IMS system?
  phrasing_ops: 3
  slug: equinor-ims-export-subscriptions-api-api
- baseURL: https://api.gateway.equinor.com/plant/ims-metadata
  baseurl_source: contract
  description: The IMS Metadata API API from Equinor — 3 operation(s) for ims metadata api.
  name: Equinor IMS Metadata API
  phrasing_intents:
  - id: get-plant-tag
    intent: Get one tag's metadata for a plant
    question: What is the description and units of a specific tag at a plant?
  - id: get-plant
    intent: List tags for a plant
    question: Which tags exist at a particular plant?
  - id: get
    intent: List all tags across all plants
    question: What tags are defined across every plant?
  - id: post
    intent: Search metadata by tag, uid or other fields
    question: Can I search tags by a list of UIDs or tag names?
  phrasing_ops: 4
  slug: equinor-ims-metadata-api-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: contract
  description: The Locations API from Equinor — 5 operation(s) for locations.
  name: Equinor Locations API
  phrasing_intents:
  - id: get-locations
    intent: List weather locations
    question: Which weather locations are available to me?
  - id: get-locations-id
    intent: Get a weather location
    question: What are the details of a specific weather location?
  - id: get-locations-id-forecasts
    intent: List forecasts for a location
    question: What forecasts are available for a weather location?
  - id: get-locations-id-forecasts-forecasttype
    intent: Get one forecast type for a location
    question: Can I get only the model or only the corrected forecast for a location?
  - id: get-locations-id-threshold-thresholdid
    intent: Get asset state for a location threshold
    question: Is a weather location's threshold breached right now?
  phrasing_ops: 5
  slug: equinor-locations-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: contract
  description: The Parameter Sets API from Equinor — 2 operation(s) for parameter sets.
  name: Equinor Parameter Sets API
  phrasing_intents:
  - id: get-parameter-sets
    intent: List weather parameter sets
    question: Which parameter sets are available for wind and wave forecasts?
  - id: get-parameter-sets-id
    intent: Get one weather parameter set
    question: What does a specific parameter set contain?
  phrasing_ops: 2
  slug: equinor-parameter-sets-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: contract
  description: The Parameters API from Equinor — 2 operation(s) for parameters.
  name: Equinor Parameters API
  phrasing_intents:
  - id: get-parameters
    intent: List weather parameters available for parameter sets
    question: Which weather parameters can I use in a parameter set?
  - id: get-parameters-name
    intent: Get details of one weather parameter
    question: What units and description does a specific parameter have?
  phrasing_ops: 2
  slug: equinor-parameters-api
- baseURL: https://api.gateway.equinor.com/plant/timeseries
  baseurl_source: contract
  description: The Query API from Equinor — 3 operation(s) for query.
  name: Equinor Query API
  phrasing_intents:
  - id: getDataByName
    intent: Get one timeseries's data points over a time window
    question: How do I pull a single timeseries' data points between two timestamps?
  - id: GetMultipleData
    intent: Get data points for many timeseries
    question: Can I fetch data for up to 100 timeseries in one request?
  - id: GetMultipleFirst
    intent: Get the earliest data point for several timeseries
    question: What was the first reading recorded for each of these timeseries?
  - id: GetMultipleLatest
    intent: Get the most recent data point for several timeseries
    question: What is the latest data point recorded for each of these timeseries?
  phrasing_ops: 4
  slug: equinor-query-api
- baseURL: https://api.gateway.equinor.com/plant/ims-subscriptions
  baseurl_source: contract
  description: The Realtime API from Equinor — 4 operation(s) for realtime.
  name: Equinor Realtime API
  phrasing_intents:
  - id: CreateRealTimeSubscription
    intent: Create a real-time subscription
    question: How do I stream a sensor's data in real time?
  - id: ListRealTimeSubscriptions
    intent: List real-time subscriptions
    question: Which sensors am I subscribed to in real time?
  - id: DeleteRealTimeSubscription
    intent: Delete a real-time subscription by sensor
    question: How do I stop real-time data for one sensor?
  - id: GetRealTimeSubscription
    intent: Get a real-time subscription for a sensor
    question: Is there an active real-time subscription for a specific sensor?
  - id: DeleteRealTimeSubscriptionByUid
    intent: Delete a real-time subscription by UID
    question: Can I delete a real-time subscription using its unique ID?
  - id: SetRealTimeDestination
    intent: Set the event hub destination for real-time data
    question: How do I send real-time data to an event hub?
  phrasing_ops: 6
  slug: equinor-realtime-api
- baseURL: https://api.gateway.equinor.com/iiot/ae
  baseurl_source: declared
  description: The Sources API from Equinor — 1 operation(s) for sources.
  name: Equinor Sources API
  phrasing_intents:
  - id: GetSources
    intent: List facilities enabled for alarms and events
    question: Which facilities are enabled for alarm and event reporting?
  phrasing_ops: 1
  slug: equinor-sources-api
- baseURL: https://api.gateway.equinor.com/bluebook
  baseurl_source: contract
  description: The Table A1s API from Equinor — 3 operation(s) for table a1s.
  name: Equinor Table A1s API
  phrasing_intents:
  - id: GetTableA1Versions
    intent: List Table A1 versions
    question: Which versions of Table A1 are available?
  - id: GetTableA1
    intent: Get a Table A1 version
    question: What does a specific Table A1 version contain?
  - id: GetLatestTableA1
    intent: Get the latest Table A1 version
    question: What is the most recently released Table A1 version?
  phrasing_ops: 3
  slug: equinor-table-a1s-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: contract
  description: The Threshold API from Equinor — 2 operation(s) for threshold.
  name: Equinor Threshold API
  phrasing_intents:
  - id: get-threshold
    intent: List weather thresholds
    question: What weather thresholds are set for my locations?
  - id: get-threshold-id
    intent: Get one weather threshold
    question: What values does a specific weather threshold use?
  phrasing_ops: 2
  slug: equinor-threshold-api
- baseURL: https://api.gateway.equinor.com/plant/timeseries
  baseurl_source: contract
  description: The Timeseries API API from Equinor — 2 operation(s) for timeseries api.
  name: Equinor Timeseries API
  phrasing_intents:
  - id: postTimeseries
    intent: Create timeseries metadata
    question: How do I register a new time series with its metadata?
  - id: Getall
    intent: List all timeseries
    question: Which time series are registered in the timeseries API?
  - id: DeleteTimeseries
    intent: Delete timeseries metadata
    question: How do I delete a time series I no longer need?
  - id: patchTimeseries
    intent: Partially update timeseries metadata
    question: Can I change just the description of a time series?
  - id: getTimeseriesById
    intent: Get a timeseries by id
    question: What unit and step does a specific time series have?
  - id: puttimeseries
    intent: Replace all timeseries metadata
    question: Can I overwrite every field of a timeseries at once?
  phrasing_ops: 6
  slug: equinor-timeseries-api-api
- baseURL: https://api.gateway.equinor.com/plant/ims-subscriptions
  baseurl_source: contract
  description: The Timeseriesid API from Equinor — 1 operation(s) for timeseriesid.
  name: Equinor Timeseriesid API
  phrasing_intents:
  - id: GetSubscriptionByTimeseriesId
    intent: Get a subscription for a timeseries ID
    question: Which subscription delivers a given IMS timeseries ID to Omnia TSDB?
  phrasing_ops: 1
  slug: equinor-timeseriesid-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: contract
  description: The Unit Profiles API from Equinor — 2 operation(s) for unit profiles.
  name: Equinor Unit Profiles API
  phrasing_intents:
  - id: get-unit-profiles
    intent: List unit profiles
    question: Which unit profiles are available for weather data?
  - id: get-unit-profiles-id
    intent: Get a unit profile
    question: What wind and wave data does a specific unit profile hold?
  phrasing_ops: 2
  slug: equinor-unit-profiles-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: contract
  description: The Units API from Equinor — 2 operation(s) for units.
  name: Equinor Units API
  phrasing_intents:
  - id: get-units
    intent: List weather units
    question: Which weather units are available for wind and wave forecasts?
  - id: get-units-name
    intent: Get a weather unit
    question: What wind and wave data does a specific unit provide?
  phrasing_ops: 2
  slug: equinor-units-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: contract
  description: The Weather API from Equinor — 2 operation(s) for weather.
  name: Equinor Weather API
  phrasing_intents:
  - id: get-forecasts
    intent: Get all forecasts for a location
    question: What wind speed and temperature does the forecast give for a latitude and longitude?
  - id: get-weather-api-forecasts-forecasttype
    intent: Get a forecast type for a location
    question: Can I request only the model forecast for a location?
  phrasing_ops: 2
  slug: equinor-weather-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The log-recognition API from Equinor — 2 operation(s) for log-recognition.
  name: Equinor Log Recognition API
  phrasing_intents:
  - id: family
    intent: Recognize a log family and unit
    question: How do I find the most likely family and unit for a log description?
  - id: upload-catalog
    intent: Upload a log family assignment catalog
    question: How do I replace the log family assignment catalog for a partition?
  phrasing_ops: 2
  slug: equinor-log-recognition-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The Marker API from Equinor — 4 operation(s) for marker.
  name: Equinor Marker API
  phrasing_intents:
  - id: post_wellboremarkerset_osdu
    intent: Create or update a wellbore markerset
    question: How do I save a set of markers along a wellbore?
  - id: del_osdu_wellboremarkerset
    intent: Delete a wellbore markerset
    question: How do I delete a wellbore markerset?
  - id: get_wellbore_markerset_osdu
    intent: Get a wellbore markerset
    question: What markers are stored in a wellbore markerset?
  - id: get_osdu_wellboremarkerset_versions
    intent: List versions of a wellbore markerset
    question: Which versions exist for a wellbore markerset?
  - id: get_osdu_wellboremarkerset_version
    intent: Get one version of a wellbore markerset
    question: Can I fetch a specific version of a wellbore markerset?
  phrasing_ops: 5
  slug: equinor-marker-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The PPFGDataset v3 API from Equinor — 9 operation(s) for ppfgdataset v3.
  name: Equinor PPFGDataset v3 API
  phrasing_intents:
  - id: create_or_update_osdu_record
    intent: Create or update a PPFG dataset record
    question: How do I create a PPFG dataset record in DDMS?
  - id: delete_osdu_record
    intent: Delete a PPFG dataset record
    question: How do I delete a PPFG dataset record?
  - id: get_osdu_record
    intent: Get a PPFG dataset record
    question: What does a PPFG dataset record contain?
  - id: get__ddms_v3_ppfgdataset__record_id__data
    intent: Read PPFG dataset data
    question: How do I read the bulk PPFG data for a record?
  - id: post__ddms_v3_ppfgdataset__record_id__data
    intent: Write PPFG data as a bulk
    question: How do I replace the whole PPFG bulk data in one write?
  - id: get__ddms_v3_ppfgdataset__record_id__sessions
    intent: List PPFG sessions on a record
    question: Which sessions are open on a PPFG dataset record?
  - id: post__ddms_v3_ppfgdataset__record_id__sessions
    intent: Start a PPFG session
    question: How do I start a session to write PPFG data in chunks?
  - id: get__ddms_v3_ppfgdataset__record_id__sessions__session_id_
    intent: Get a PPFG session
    question: What is the status of a PPFG session?
  phrasing_ops: 13
  slug: equinor-ppfgdataset-v3-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The Trajectory v3 API from Equinor — 9 operation(s) for trajectory v3.
  name: Equinor Trajectory v3 API
  phrasing_intents:
  - id: post_wellboretrajectory_osdu
    intent: Create or update a wellbore trajectory record
    question: How do I create a wellbore trajectory record in the data lake?
  - id: del_osdu_wellboretrajectory
    intent: Delete a wellbore trajectory record
    question: How do I delete a wellbore trajectory record?
  - id: get_wellbore_trajectory_osdu
    intent: Get a wellbore trajectory record
    question: What are the details of a wellbore trajectory record?
  - id: get__ddms_v3_wellboretrajectories__record_id__data
    intent: Read the bulk data of a wellbore trajectory
    question: How do I read the bulk data of a wellbore trajectory?
  - id: post__ddms_v3_wellboretrajectories__record_id__data
    intent: Write bulk data to a wellbore trajectory
    question: How do I bulk write data to a wellbore trajectory record?
  - id: get__ddms_v3_wellboretrajectories__record_id__sessions
    intent: List sessions on a wellbore trajectory
    question: Which sessions are open on a wellbore trajectory?
  - id: post__ddms_v3_wellboretrajectories__record_id__sessions
    intent: Start a session on a wellbore trajectory
    question: How do I start a session to write bulk data to a wellbore trajectory?
  - id: get__ddms_v3_wellboretrajectories__record_id__sessions__session_id_
    intent: Get a wellbore trajectory session
    question: What is the status of a session on a wellbore trajectory?
  phrasing_ops: 13
  slug: equinor-trajectory-v3-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The Well API from Equinor — 4 operation(s) for well.
  name: Equinor Well API
  phrasing_intents:
  - id: post_well_osdu
    intent: Create or update a well record
    question: How do I create a well record in the OSDU data lake?
  - id: del_osdu_well
    intent: Delete a well record
    question: How do I delete a well record?
  - id: get_well_osdu
    intent: Get a well record
    question: How do I read a well record by its id?
  - id: get_osdu_well_versions
    intent: List all versions of a well
    question: What versions exist for a well record?
  - id: get_osdu_well_version
    intent: Get one version of a well
    question: How do I read a specific version of a well?
  phrasing_ops: 5
  slug: equinor-well-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The Wellbore API from Equinor — 4 operation(s) for wellbore.
  name: Equinor Wellbore API
  phrasing_intents:
  - id: post_wellbore_osdu
    intent: Create or update a wellbore record
    question: How do I create a wellbore record in the OSDU data lake?
  - id: del_osdu_wellbore
    intent: Delete a wellbore record
    question: How do I delete a wellbore record?
  - id: get_wellbore_osdu
    intent: Get a wellbore record
    question: How do I read a single wellbore record by its id?
  - id: get_osdu_wellbore_versions
    intent: List a wellbore's versions
    question: What versions exist for a wellbore record?
  - id: get_osdu_wellbore_version
    intent: Get one version of a wellbore
    question: How do I read a specific version of a wellbore?
  phrasing_ops: 5
  slug: equinor-wellbore-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The Wellbore DDMS API from Equinor — 3 operation(s) for wellbore ddms.
  name: Equinor Wellbore DDMS API
  phrasing_intents:
  - id: get__about
    intent: Get service build information
    question: Which version of the service is deployed?
  - id: get__ddms_v3_info
    intent: Get DDMS v3 service info
    question: What does the DDMS v3 service report about itself?
  - id: get__version
    intent: Get the API version
    question: Which version of this API are we calling?
  phrasing_ops: 3
  slug: equinor-wellbore-ddms-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The Wellbore IntervalSet API from Equinor — 4 operation(s) for wellbore intervalset.
  name: Equinor Wellbore IntervalSet API
  phrasing_intents:
  - id: post_wellboreintervalsetid_osdu
    intent: Create or update a wellbore interval set
    question: How do I save a wellbore interval set to the data lake?
  - id: del_osdu_wellboreintervalsetid
    intent: Delete a wellbore interval set
    question: How do I delete a wellbore interval set?
  - id: get_wellboreintervalsetid_osdu
    intent: Get a wellbore interval set
    question: How do I read one wellbore interval set by its ID?
  - id: get_osdu_wellboreintervalsetid_versions
    intent: List versions of a wellbore interval set
    question: Which versions exist for a wellbore interval set?
  - id: get_osdu_wellboreintervalsetid_version
    intent: Get one version of a wellbore interval set
    question: How do I fetch a specific version of an interval set?
  phrasing_ops: 5
  slug: equinor-wellbore-intervalset-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The WellLog Acquisition API from Equinor — 4 operation(s) for welllog acquisition.
  name: Equinor WellLog Acquisition API
  phrasing_intents:
  - id: post_welllogacquisitionid_osdu
    intent: Create or update a well log acquisition record
    question: How do I record a new wireline log acquisition in OSDU?
  - id: del_osdu_welllogacquisitionid
    intent: Delete a well log acquisition record
    question: How do I delete a wireline log acquisition record?
  - id: get_welllogacquisitionid_osdu
    intent: Get a well log acquisition record
    question: How do I fetch one WellLogAcquisition record by its id?
  - id: get_osdu_welllogacquisitionid_versions
    intent: List versions of a well log acquisition
    question: What versions exist for a wireline log acquisition record?
  - id: get_osdu_welllogacquisitionid_version
    intent: Get one version of a well log acquisition
    question: How do I fetch a specific version of a wireline log acquisition?
  phrasing_ops: 5
  slug: equinor-welllog-acquisition-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The WellLog API from Equinor — 11 operation(s) for welllog.
  name: Equinor Well Log API
  phrasing_intents:
  - id: post_welllog_osdu
    intent: Create or update a WellLog record
    question: How do I create a WellLog record in the Wellbore DDMS data lake?
  - id: del_osdu_welllog
    intent: Delete a WellLog record
    question: How do I delete a WellLog record?
  - id: get_welllog_osdu
    intent: Get a WellLog record
    question: What does a WellLog record contain?
  - id: get__ddms_v3_welllogs__record_id__data
    intent: Read WellLog bulk data
    question: How do I read the bulk log data for a WellLog?
  - id: write_record_data
    intent: Write WellLog bulk data as a new version
    question: How do I write a complete bulk data set to a WellLog?
  - id: get__ddms_v3_welllogs__record_id__data_statistics
    intent: Get WellLog data statistics
    question: What are the statistics for a WellLog's bulk data?
  - id: get__ddms_v3_welllogs__record_id__sessions
    intent: List WellLog write sessions
    question: Which write sessions exist for a WellLog?
  - id: post__ddms_v3_welllogs__record_id__sessions
    intent: Start a write session on a WellLog
    question: How do I start a session to write WellLog bulk data?
  phrasing_ops: 16
  slug: equinor-welllog-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The WellPressureTestRawMeasurement v3 API from Equinor — 9 operation(s) for wellpressuretestrawmeasurement v3.
  name: Equinor WellPressureTestRawMeasurement v3 API
  phrasing_intents:
  - id: post__ddms_v3_wellpressuretestrawmeasurement
    intent: Create or update a pressure test raw measurement record
    question: How do I create a record of raw pressure test measurements for a wellbore?
  - id: delete__ddms_v3_wellpressuretestrawmeasurement__record_id_
    intent: Delete a pressure test raw measurement record
    question: How do I delete a pressure test raw measurement record?
  - id: get__ddms_v3_wellpressuretestrawmeasurement__record_id_
    intent: Get a pressure test raw measurement record
    question: How do I look up a pressure test raw measurement record by its ID?
  - id: get__ddms_v3_wellpressuretestrawmeasurement__record_id__data
    intent: Read pressure test raw measurement data
    question: How do I read the raw pressure test data for a record?
  - id: post__ddms_v3_wellpressuretestrawmeasurement__record_id__data
    intent: Write pressure test data as a bulk
    question: How do I bulk write pressure test data to a record?
  - id: get__ddms_v3_wellpressuretestrawmeasurement__record_id__sessions
    intent: List sessions on a pressure test record
    question: Which sessions are open on a pressure test raw measurement record?
  - id: post__ddms_v3_wellpressuretestrawmeasurement__record_id__sessions
    intent: Start a session on a pressure test record
    question: How do I start a session to write pressure test data in chunks?
  - id: get__ddms_v3_wellpressuretestrawmeasurement__record_id__sessions__session_id_
    intent: Get a pressure test session
    question: How do I check the status of a pressure test session?
  phrasing_ops: 13
  slug: equinor-wellpressuretestrawmeasurement-v3-api
- baseURL: https://api.gateway.equinor.com/plant/ims-metadata
  baseurl_source: declared
  description: The Facets API from Equinor — 1 operation(s) for facets.
  name: Equinor Facets API
  phrasing_intents:
  - id: get-facets-facet
    intent: Count tags for a facet
    question: How many tags exist for a given plantSapCode or plantStidCode facet?
  phrasing_ops: 1
  slug: equinor-facets-api
- baseURL: https://api.gateway.equinor.com/plant/ims-metadata
  baseurl_source: declared
  description: The Search API from Equinor — 4 operation(s) for search.
  name: Equinor Search API
  phrasing_intents:
  - id: get-search-tag
    intent: Search tags across all plants
    question: How do I find all tags matching a name across every plant?
  - id: post-search
    intent: Search tags with a POST body
    question: Is there a POST endpoint for searching tags with a request body?
  - id: GetSearch
    intent: Search all time series
    question: What is the maximum number of time series a single search can return?
  - id: get-plant-search-tag
    intent: Search a tag at one plant
    question: How do I look up a tag's metadata at a specific plant?
  - id: GetSearchByQuery
    intent: Search IMS metadata timeseries
    question: How do I search all IMS metadata tags by name, description or unit?
  phrasing_ops: 5
  slug: equinor-search-api
- baseURL: https://api.gateway.equinor.com/iiot/ae
  baseurl_source: declared
  description: The Streaming API from Equinor — 4 operation(s) for streaming.
  name: Equinor Streaming API
  phrasing_intents:
  - id: CreateSubscriptions
    intent: Subscribe a facility to alarm and event streaming
    question: How do I start streaming alarms and events for a facility?
  - id: DeleteSubscription
    intent: Delete a facility's streaming subscription
    question: How do I stop streaming alarms for a facility?
  - id: GetSubscriptions
    intent: List all streaming subscriptions
    question: Which facilities are currently subscribed to alarm and event streaming?
  - id: CreateSubscriptions
    intent: Subscribe to alarm and event streams
    question: Can I subscribe to live alarms and events from the streaming API?
  - id: SetRealTimeDestination
    intent: Set the real-time stream destination
    question: How do I send streaming alarms and events to an EventHub?
  - id: DeleteSubscriptions
    intent: Delete a streaming subscription by ID
    question: How do I delete a streaming subscription by its ID?
  phrasing_ops: 6
  slug: equinor-streaming-api
- baseURL: https://api.gateway.equinor.com/plant/ims-subscriptions
  baseurl_source: declared
  description: The Uid API from Equinor — 3 operation(s) for uid.
  name: Equinor Uid API
  phrasing_intents:
  - id: GetSubscriptionByUIds
    intent: Look up subscriptions by unique id
    question: Can I fetch a subscription by its unique id?
  - id: GetSubscriptionByUId
    intent: Get a subscription by one unique ID
    question: How do I fetch a single subscription by its unique ID?
  - id: get-uid-uid
    intent: Get a tag by its unique ID
    question: How do I fetch a single tag using its unique ID?
  phrasing_ops: 3
  slug: equinor-uid-api
artifact_total: 81
common:
- group: build
  href: https://artifacts.apis.io/equinor/integrations/equinor-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/equinor-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/equinor/capabilities/equinor-capability-edges.yml
  title: Equinor Business Capability Map
  type: CapabilityMap
  url: capabilities/equinor-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/equinor/agentic-access/equinor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/equinor-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/equinor/rules/equinor-stormgeo-api-docs-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/equinor-stormgeo-api-docs-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/equinor/rules/equinor-rules.yml
  title: ''
  type: Spectral
  url: rules/equinor-rules.yml
- group: design
  href: https://artifacts.apis.io/equinor/json-ld/equinor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/equinor-context.jsonld
- group: design
  href: https://artifacts.apis.io/equinor/vocabulary/equinor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/equinor-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/equinor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/equinor/data-model/equinor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/equinor-data-model.yml
- group: operate
  href: https://artifacts.apis.io/equinor/changelog/equinor-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/equinor-changelog.yml
- group: design
  href: https://artifacts.apis.io/equinor/conventions/equinor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/equinor-conventions.yml
- group: start
  href: https://artifacts.apis.io/equinor/sandbox/equinor-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/equinor-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/equinor/security/equinor-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/equinor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/equinor/scopes/equinor-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/equinor-scopes.yml
- group: operate
  href: https://artifacts.apis.io/equinor/lifecycle/equinor-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/equinor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/equinor/lifecycle/equinor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/equinor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/equinor/errors/equinor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/equinor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/equinor/conformance/equinor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/equinor-conformance.yml
- group: other
  href: https://artifacts.apis.io/equinor/overlays/equinor-alarm-events-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/equinor-alarm-events-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/equinor/well-known/equinor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/equinor-security.txt
- group: auth
  href: https://artifacts.apis.io/equinor/well-known/equinor-data-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/equinor-data-security.txt
- group: agent
  href: https://artifacts.apis.io/equinor/well-known/equinor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/equinor-well-known.yml
- group: other
  href: https://artifacts.apis.io/equinor/hosts/equinor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/equinor-hosts.yml
- group: other
  href: https://artifacts.apis.io/equinor/vendors/equinor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/equinor-vendors.yml
- group: build
  href: https://artifacts.apis.io/equinor/packages/equinor-packages.yml
  title: ''
  type: SDKs
  url: packages/equinor-packages.yml
- group: build
  href: https://artifacts.apis.io/equinor/packages/equinor-packages.yml
  title: ''
  type: Packages
  url: packages/equinor-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.equinor.com/
- group: auth
  href: https://artifacts.apis.io/equinor/authentication/equinor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/equinor-authentication.yml
- group: auth
  href: https://artifacts.apis.io/equinor/security/equinor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/equinor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/equinor/security/equinor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/equinor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.equinor.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.equinor.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.equinor.com/apis
- group: start
  title: ''
  type: Login
  url: https://api.equinor.com/signin
- group: docs
  title: ''
  type: APIDesignGuidelines
  url: https://github.com/equinor/api-strategy/blob/master/docs/rest_guidelines.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/equinor
- group: company
  title: ''
  type: News
  url: https://www.equinor.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.equinor.com/about-us/contact-us
- group: other
  title: ''
  type: OpenData
  url: https://www.equinor.com/energy/data-sharing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.equinor.com/about-us/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.equinor.com/about-us/privacy-policy
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/equinor/stormgeo-api-docs/blob/232483b73728eff43a7f46ad40e485222bc8212c/openapi-linter/.spectral.yml
- group: commercial
  href: https://artifacts.apis.io/equinor/terms/equinor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/equinor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/equinor/privacy/equinor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/equinor-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/equinor/data-license/equinor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/equinor-data-license.yml
coverage:
  checked: '2026-11-09'
  detail: developer.equinor.com redirects to Microsoft OAuth login, blocking access to API docs.
  evidence:
  - status: 302
    url: https://developer.equinor.com
  reason: auth-required
  state: gated
created: '2026-10-09'
description: Equinor ASA is an international energy company headquartered in Norway, with around 25,000 employees and offices in more than 20 countries (per equinor.com). It operates oil, gas, renewables and low-carbon businesses, runs a public Equinor API portal at api.equinor.com (built on Azure API Management) listing its APIs and products, publishes REST API guidelines in its api-strategy GitHub repository, shares open energy data, and maintains a large open-source presence at github.com/equinor.
image: https://cdn.equinor.com/images/h61q9gi9/global/a8acf96481d898337d1a0ac4374880b88e3afb75-6489x4326.jpg?rect=0,468,6489,3391&w=1200&h=627&fit=crop&auto=format
json_schemas:
- name: Allowedlocations
  property_count: 2
  slug: equinor-allowedlocations
- name: CountDto
  property_count: 4
  slug: equinor-count-dto
- name: DatapointsResponseDto
  property_count: 5
  slug: equinor-datapoints-response-dto
- name: DestinationSetModel
  property_count: 1
  slug: equinor-destination-set-model
- name: EventDto
  property_count: 6
  slug: equinor-event-dto
- name: FacetResponse
  property_count: 1
  slug: equinor-facet-response
- name: Forecast
  property_count: 7
  slug: equinor-forecast
- name: MessageModel
  property_count: 3
  slug: equinor-message-model
- name: MetadataItemResponse_v2
  property_count: 2
  slug: equinor-metadata-item-response-v2
- name: MetadataPagedResponse_v2
  property_count: 4
  slug: equinor-metadata-paged-response-v2
- name: Point
  property_count: 9
  slug: equinor-point
- name: PostRequest-27
  property_count: 0
  slug: equinor-post-request-27
- name: PostRequest-28
  property_count: 0
  slug: equinor-post-request-28
- name: PostRequest-29
  property_count: 0
  slug: equinor-post-request-29
- name: RawDatapointsResponseDto
  property_count: 5
  slug: equinor-raw-datapoints-response-dto
- name: RtSubscriptionsDto
  property_count: 2
  slug: equinor-rt-subscriptions-dto
- name: SourceModelDto
  property_count: 1
  slug: equinor-source-model-dto
- name: SubscriptionCreateModel
  property_count: 5
  slug: equinor-subscription-create-model
- name: SubscriptionListResponse
  property_count: 1
  slug: equinor-subscription-list-response
- name: SubscriptionsCompleteDto
  property_count: 3
  slug: equinor-subscriptions-complete-dto
- name: TableA1Response
  property_count: 3
  slug: equinor-table-a1-response
- name: TableA1SummaryResponseTableA1ListResponse
  property_count: 1
  slug: equinor-table-a1-summary-response-table-a1-list-response
- name: TimeseriesPagedResponse
  property_count: 4
  slug: equinor-timeseries-paged-response
- name: TimeseriesPatchRequestModel
  property_count: 8
  slug: equinor-timeseries-patch-request-model
- name: TimeseriesPutRequestModel
  property_count: 8
  slug: equinor-timeseries-put-request-model
- name: TimeseriesRequestModel
  property_count: 8
  slug: equinor-timeseries-request-model
- name: UidPostRequest
  property_count: 0
  slug: equinor-uid-post-request
jsonld:
- class_count: 95
  name: Equinor Context
  property_count: 160
  slug: equinor-context
layout: provider
modified: '2026-10-09'
name: Equinor
nav: Providers
network: true
overview: 'Equinor publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Allowed Locations API, Create API, Data API, and 34 more. Tagged areas include Company, Energy, Oil and Gas, Renewables, and Norway.


  The Equinor catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Equinor''s developer surface includes changelog, sandbox, documentation, authentication, API reference, product news, support, and 38 more developer resources.'
plans:
- name: Equinor Plans Pricing
  plan_count: 0
  slug: equinor-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Equinor Rate Limits
  slug: equinor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Equinor API Rules
  rule_count: 55
  severity_counts:
    error: 33
    hint: 0
    info: 4
    warn: 18
  slug: equinor-rules
- authorship: provider
  effective_rule_count: 42
  extends:
  - spectral:oas
  name: Equinor — stormgeo api docs rules
  rule_count: 1
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 0
  slug: equinor-stormgeo-api-docs-spectral-rules
scopes:
- name: Equinor Scopes
  scope_count: 3
  slug: equinor-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 13.2
      score: 28.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 47.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.14
  coverage:
    artifact_dirs: 38
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 35.6
    contract_quality: 67.7
    developer_ergonomics: 43.6
    discoverability: 83.9
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 70.3
      derived: 0
      marker_coverage: 0.0
      total: 37
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 28.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/equinor/equinor-2026-10-11T104250.png
security:
- kind: authentication
  name: Equinor Authentication
  slug: equinor-authentication
  summary_line: apiKey/oauth2 · 5 schemes
- kind: domain-security
  name: Equinor Domain Security
  slug: equinor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Equinor Vulnerability Disclosure
  slug: equinor-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 7
skills:
- name: bluebook-table-a1
  slug: equinor-bluebook-table-a1
  url: https://artifacts.apis.io/equinor/skills/equinor-bluebook-table-a1.md
- name: ims-realtime-subscription
  slug: equinor-ims-realtime-subscription
  url: https://artifacts.apis.io/equinor/skills/equinor-ims-realtime-subscription.md
- name: lookup-ims-tag
  slug: equinor-lookup-ims-tag
  url: https://artifacts.apis.io/equinor/skills/equinor-lookup-ims-tag.md
- name: query-alarms-and-events
  slug: equinor-query-alarms-and-events
  url: https://artifacts.apis.io/equinor/skills/equinor-query-alarms-and-events.md
- name: read-timeseries-data
  slug: equinor-read-timeseries-data
  url: https://artifacts.apis.io/equinor/skills/equinor-read-timeseries-data.md
- name: stormgeo-location-forecast
  slug: equinor-stormgeo-location-forecast
  url: https://artifacts.apis.io/equinor/skills/equinor-stormgeo-location-forecast.md
- name: write-timeseries-data
  slug: equinor-write-timeseries-data
  url: https://artifacts.apis.io/equinor/skills/equinor-write-timeseries-data.md
slug: equinor
tags:
- Company
- Energy
- Oil and Gas
- Renewables
- Norway
- Open Data
- Open Source
website: https://www.equinor.com/
---
