---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Department of Interior Agentic Access
  operation_count: 317
  slug: doi-agentic-access
  summary_line: 317 operations
api_count: 6
apis:
- description: The National Park Service Data API provides authoritative data about NPS sites including parks, alerts, campgrounds, events, visitor centers, news releases, articles, and educational lesson plans. Acc
  name: NPS Data API
  slug: nps-data-api
- description: Real-time earthquake data feeds, notifications, and web services providing access to seismic event data including location, magnitude, depth, and related hazard information. Supports GeoJSON, QuakeML,
  name: USGS Earthquake Hazards Web Services
  slug: usgs-earthquake-hazards-web-services
- description: API access to the USGS Mineral Resources Data System (MRDS) and related mineral deposit databases. Supports geographic queries, bounding box searches, point queries, and access to data on mineral depo
  name: USGS Mineral Resources Data API
  slug: usgs-mineral-resources-data-api
- description: Bureau of Land Management geospatial REST services providing access to federal land status, cadastral data (Public Land Survey System), mineral rights boundaries, and other BLM-managed land data throu
  name: BLM GIS REST Services
  slug: blm-gis-rest-services
- description: ScienceBase provides collaborative scientific data management infrastructure enabling upload, documentation, sharing, and discovery of USGS scientific data using standards-compliant REST web services.
  name: USGS ScienceBase API
  slug: usgs-sciencebase-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  conformant_ops: 0
  description: Code identifying the agency or organization used for site information, data sources, and permitting agencies. Agency codes are fixed values assigned by the National Water Information System (NWIS).
  name: Department of Interior Agency Codes API
  slug: doi-agency-codes-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  conformant_ops: 0
  description: The recommended vertical datum is NAVD88 (North American Vertical Datum of 1988) where applicable as stated in Office of Information Technical Memo 2002.01. NGVD29 (National Geodetic Vertical Datum of
  name: Department of Interior Altitude Datums API
  slug: doi-altitude-datums-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  conformant_ops: 0
  description: Local aquifers in USGS data are identified by an aquifer name and geohydrologic unit code (a three-digit number related to the age of the formation, followed by a 4 or 5 character abbreviation for the
  name: Department of Interior Aquifer Codes API
  slug: doi-aquifer-codes-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  conformant_ops: 0
  description: Groundwater occurs in aquifers under two different conditions. Where water only partly fills an aquifer, the upper surface is free to rise and decline. These aquifers are referred to as unconfined (or
  name: Department of Interior Aquifer Types API
  slug: doi-aquifer-types-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  conformant_ops: 0
  description: Channel measurements taken as part of streamflow field measurements.
  name: Department of Interior Channel Measurements API
  slug: doi-channel-measurements-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  conformant_ops: 0
  description: Citations associated with water measurement methods.
  name: Department of Interior Citations API
  slug: doi-citations-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  conformant_ops: 0
  description: This endpoint combines metadata from timeseries and field measurements collections by site.
  name: Department of Interior Combined Metadata API
  slug: doi-combined-metadata-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  conformant_ops: 0
  description: Continuous data are collected via automated sensors installed at a monitoring location. They are collected at a high frequency and often at a fixed 15-minute interval. Depending on the specific monito
  name: Department of Interior Continuous API
  slug: doi-continuous-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: Appropriate code on the schedule to indicate the accuracy of the latitude-longitude values.
  name: Department of Interior Coordinate Accuracy Codes API
  slug: doi-coordinate-accuracy-codes-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: Horizontal datum code for the latitude/longitude coordinates. There are currently more than 300 horizontal datums available for entry.
  name: Department of Interior Coordinate Datum Codes API
  slug: doi-coordinate-datum-codes-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: Methods used to determine latitude-longitude values.
  name: Department of Interior Coordinate Method Codes API
  slug: doi-coordinate-method-codes-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: The name of the county or county equivalent (parish, borough, planning reagion, etc.) in which the site is located. List includes Census Bureau FIPS county codes, names and associated Country and Stat
  name: Department of Interior Counties API
  slug: doi-counties-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: FIPS country codes and names.
  name: Department of Interior Countries API
  slug: doi-countries-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: Daily data provide one data value to represent water conditions for the day. Throughout much of the history of the USGS, the primary water data available was daily data collected manually at the monit
  name: Department of Interior Daily API
  slug: doi-daily-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: Field measurements are physically measured values collected during a visit to the monitoring location. Field measurements consist of measurements of gage height and discharge, and readings of groundwa
  name: Department of Interior Field Measurements API
  slug: doi-field-measurements-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: This endpoint provides metadata about field measurement collections, including when the earliest and most recent observations for a parameter occurred at a monitoring location and its units.
  name: Department of Interior Field Measurements Metadata API
  slug: doi-field-measurements-metadata-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: 'Hydrologic units are geographic areas representing part or all of a surface drainage basin or distinct hydrologic feature identified by a unique number (HUC), and a name. The United States is divided '
  name: Department of Interior Hydrologic Unit Codes API
  slug: doi-hydrologic-unit-codes-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: This endpoint provides the most recent observation for each time series of continuous data. Continuous data are collected via automated sensors installed at a monitoring location. They are collected a
  name: Department of Interior Latest Continuous API
  slug: doi-latest-continuous-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: Daily data provide one data value to represent water conditions for the day. Throughout much of the history of the USGS, the primary water data available was daily data collected manually at the monit
  name: Department of Interior Latest Daily API
  slug: doi-latest-daily-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: Field measurements are physically measured values collected during a visit to the monitoring location. Field measurements consist of measurements of gage height and discharge, and readings of groundwa
  name: Department of Interior Latest Field Measurements API
  slug: doi-latest-field-measurements-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: Medium refers to the specific environmental medium from which the sample was collected. Medium type differs from site type because one site type, such as surface water, could have data for several med
  name: Department of Interior Medium Codes API
  slug: doi-medium-codes-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: Categorical standards for methods describing the associated data's appropriateness for an intended use.
  name: Department of Interior Method Categories API
  slug: doi-method-categories-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: Citation identifiers for water measurement methods.
  name: Department of Interior Method Citations API
  slug: doi-method-citations-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: Water measurement or water-quality analytical methods. Codes and descriptions defining a method for calculating or measuring the value of a water quality or quantity parameter. Method codes are associ
  name: Department of Interior Methods API
  slug: doi-methods-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: Location information is basic information about the monitoring location including the name, identifier, agency responsible for data collection, and the date the location was established. It also inclu
  name: Department of Interior Monitoring Locations API
  slug: doi-monitoring-locations-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: National aquifers are the principal aquifers or aquifer systems in the United States, defined as regionally extensive aquifers or aquifer systems that have the potential to be used as a source of pota
  name: Department of Interior National Aquifer Codes API
  slug: doi-national-aquifer-codes-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: Parameter codes are 5-digit codes and associated descriptions used to identify the constituent measured and the units of measure. Some parameter code definitions include information about the sampling
  name: Department of Interior Parameter Codes API
  slug: doi-parameter-codes-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: Annual peak flow values are the maximum instantaneous streamflow values recorded at a particular site for the entire water year from October 1 to September 30. Note that the annual peak flow value may
  name: Department of Interior Peaks API
  slug: doi-peaks-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: Code indicating the reliability of the data available for the site.
  name: Department of Interior Reliability Codes API
  slug: doi-reliability-codes-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: These APIs provide OGC-compliant interfaces to USGS water data, letting you download continuous sensor measurements, discrete field measurements, metadata about monitoring locations, and more.
  name: Department of Interior Server API
  slug: doi-server-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: The hydrologic cycle setting or a man-made feature thought to affect the hydrologic conditions measured at a site. Primary and secondary site types associated with data collection sites. All sites hav
  name: Department of Interior Site Types API
  slug: doi-site-types-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: State name or territory. Includes U.S. states and foreign entities classified under FIPS as 'Principal Administrative Divisions'.
  name: Department of Interior States API
  slug: doi-states-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: Statistic codes.
  name: Department of Interior Statistic Codes API
  slug: doi-statistic-codes-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: 'Daily data and continuous measurements are grouped into time series, which represent a collection of observations of a single parameter, potentially aggregated using a standard statistic, at a single '
  name: Department of Interior Time Series Metadata API
  slug: doi-time-series-metadata-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: The ISO 8601 standard defines time zone offsets as a numerical value added to a local time to convert it to Coordinated Universal Time (UTC), either as +hh:mm or -hh:mm, or represented by the letter Z
  name: Department of Interior Time Zone Codes API
  slug: doi-time-zone-codes-api
- baseURL: https://api.waterdata.usgs.gov/ogcapi/v0
  baseurl_source: contract
  description: The code that best describes the topographic setting in which the site is located. Topographic setting refers to the geomorphic features in the vicinity of the site.
  name: Department of Interior Topographic Codes API
  slug: doi-topographic-codes-api
- description: Department-wide open-data catalog at data.doi.gov, including datasets from all Interior bureaus.
  name: DOI Open Data Catalog
  slug: doi-open-data
- description: U.S. Fish and Wildlife Service data on listed species under the Endangered Species Act and the National Wildlife Refuge System.
  name: USFWS Environmental Conservation Online System (ECOS) API
  slug: usfws-environmental-conservation-api
- description: Reclamation reservoir, dam, and water-operations data for the western United States.
  name: Bureau of Reclamation Water Data
  slug: bor-water-data
- description: Office of Natural Resources Revenue datasets on royalty, rent, and bonus revenue from federal energy and mineral production.
  name: ONRR Natural Resources Revenue Data
  slug: onrr-revenue-data
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Park alerts and emergencies
  name: Department of Interior Alerts API
  slug: doi-alerts-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: News articles and releases
  name: Department of Interior Articles API
  slug: doi-articles-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Campground listings
  name: Department of Interior Campgrounds API
  slug: doi-campgrounds-api
- baseURL: https://earthquake.usgs.gov/fdsnws/event/1
  baseurl_source: contract
  description: Event count queries
  name: Department of Interior Counts API
  slug: doi-counts-api
- baseURL: https://waterservices.usgs.gov/nwis
  baseurl_source: contract
  description: Daily statistical values
  name: Department of Interior Daily Values API
  slug: doi-dailyvalues-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Park events
  name: Department of Interior Events API
  slug: doi-events-api
- baseURL: https://waterservices.usgs.gov/nwis
  baseurl_source: contract
  description: Real-time instantaneous values
  name: Department of Interior Instantaneous Values API
  slug: doi-instantaneousvalues-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: National parks
  name: Department of Interior Parks API
  slug: doi-parks-api
- baseURL: https://waterservices.usgs.gov/nwis
  baseurl_source: contract
  description: Water-monitoring sites
  name: Department of Interior Sites API
  slug: doi-sites-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve categories of activities (astronomy, hiking, wildlife watching, etc.) possible in national parks.
  name: Department of Interior Activities API
  slug: doi-activities-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve national parks that are related to particular categories of activity (astronomy, hiking, wildlife watching, etc.).
  name: Department of Interior Activities/parks API
  slug: doi-activities-parks-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve the amenity types (accessible restrooms, fire pit, picnic area, etc.) available in national parks.
  name: Department of Interior Amenities API
  slug: doi-amenities-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve "places" within national parks that have different amenities. (For more about "place" assets, see below.)
  name: Department of Interior Amenities/parksplaces API
  slug: doi-amenities-parksplaces-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve visitor centers within national parks that have different amenities.
  name: Department of Interior Amenities/parksvisitorcenters API
  slug: doi-amenities-parksvisitorcenters-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve fees and passes information created by national parks and other NPS entities.
  name: Department of Interior Feespasses API
  slug: doi-feespasses-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve lesson plans created by national parks and other NPS entities.
  name: Department of Interior Lessonplans API
  slug: doi-lessonplans-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve geometry boundaries for park specified by a site code. (e.g. abli)
  name: Department of Interior Mapdata/parkboundaries API
  slug: doi-mapdata-parkboundaries-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve metadata relating to audio files created by national parks.
  name: Department of Interior Multimedia/audio API
  slug: doi-multimedia-audio-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve galleries created by national parks and other NPS entities.
  name: Department of Interior Multimedia/galleries API
  slug: doi-multimedia-galleries-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve gallery assets by unique asset id, or gallery id, etc.
  name: Department of Interior Multimedia/galleries/assets API
  slug: doi-multimedia-galleries-assets-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve metadata relating to videos created by national parks.
  name: Department of Interior Multimedia/videos API
  slug: doi-multimedia-videos-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve news releases created by national parks and other NPS entities.
  name: Department of Interior Newsreleases API
  slug: doi-newsreleases-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve information related to parking lots created by national parks and other NPS entities.
  name: Department of Interior Parkinglots API
  slug: doi-parkinglots-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve locations (see "campgrounds", "places", and "visitorcenters") that have national park passport stamps.
  name: Department of Interior Passportstamplocations API
  slug: doi-passportstamplocations-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve articles providing a synopsis of specific people related to national parks.
  name: Department of Interior People API
  slug: doi-people-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve articles providing a synopsis of specific places related to national parks.
  name: Department of Interior Places API
  slug: doi-places-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve information relating to road events by park and/or type of event (incident or workzone)
  name: Department of Interior Roadevents API
  slug: doi-roadevents-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve suggested things to do recommended by and for specific national parks.
  name: Department of Interior Thingstodo API
  slug: doi-thingstodo-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve categories of topics (American revolution, music, women's history, etc.) relating to national parks.
  name: Department of Interior Topics API
  slug: doi-topics-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve national parks that are related to particular categories of topics (American revolution, music, women's history, etc.).
  name: Department of Interior Topics/parks API
  slug: doi-topics-parks-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve tours with stops at the special places, campgrounds, and visitor centers found within national parks.
  name: Department of Interior Tours API
  slug: doi-tours-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve data about National Park Service visitor centers including addresses, contacts, description, hours of operation, etc.
  name: Department of Interior Visitorcenters API
  slug: doi-visitorcenters-api
- baseURL: https://developer.nps.gov/api/v1
  baseurl_source: declared
  description: Retrieve metadata about National Park Service streaming and non-streaming web cams.
  name: Department of Interior Webcams API
  slug: doi-webcams-api
artifact_total: 140
collections:
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes API
  slug: open-doi-agency-codes-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes altitude-datums API
  slug: open-doi-altitude-datums-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes aquifer-codes API
  slug: open-doi-aquifer-codes-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes aquifer-types API
  slug: open-doi-aquifer-types-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes channel-measurements API
  slug: open-doi-channel-measurements-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes citations API
  slug: open-doi-citations-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes combined-metadata API
  slug: open-doi-combined-metadata-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes continuous API
  slug: open-doi-continuous-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes coordinate-accuracy-codes API
  slug: open-doi-coordinate-accuracy-codes-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes coordinate-datum-codes API
  slug: open-doi-coordinate-datum-codes-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes coordinate-method-codes API
  slug: open-doi-coordinate-method-codes-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes counties API
  slug: open-doi-counties-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes countries API
  slug: open-doi-countries-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes daily API
  slug: open-doi-daily-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes field-measurements API
  slug: open-doi-field-measurements-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes field-measurements-metadata API
  slug: open-doi-field-measurements-metadata-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes hydrologic-unit-codes API
  slug: open-doi-hydrologic-unit-codes-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes latest-continuous API
  slug: open-doi-latest-continuous-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes latest-daily API
  slug: open-doi-latest-daily-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes latest-field-measurements API
  slug: open-doi-latest-field-measurements-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes medium-codes API
  slug: open-doi-medium-codes-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes method-categories API
  slug: open-doi-method-categories-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes method-citations API
  slug: open-doi-method-citations-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes methods API
  slug: open-doi-methods-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes monitoring-locations API
  slug: open-doi-monitoring-locations-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes national-aquifer-codes API
  slug: open-doi-national-aquifer-codes-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes parameter-codes API
  slug: open-doi-parameter-codes-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes peaks API
  slug: open-doi-peaks-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes reliability-codes API
  slug: open-doi-reliability-codes-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes server API
  slug: open-doi-server-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes site-types API
  slug: open-doi-site-types-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes states API
  slug: open-doi-states-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes statistic-codes API
  slug: open-doi-statistic-codes-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes time-series-metadata API
  slug: open-doi-time-series-metadata-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes time-zone-codes API
  slug: open-doi-time-zone-codes-api
- collection_type: open
  name: USGS Water Data OGC APIs agency-codes topographic-codes API
  slug: open-doi-topographic-codes-api
common:
- group: docs
  title: ''
  type: Documentation
  url: https://www.doi.gov/developer
- group: docs
  title: ''
  type: Documentation
  url: https://www.doi.gov/developer
- group: design
  href: https://artifacts.apis.io/doi/rules/doi-rules.yml
  title: ''
  type: Spectral
  url: rules/doi-rules.yml
- group: design
  href: https://artifacts.apis.io/doi/rules/doi-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/doi-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/doi/json-ld/doi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/doi-context.jsonld
- group: design
  href: https://artifacts.apis.io/doi/vocabulary/doi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/doi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/doi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/doi/data-model/doi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/doi-data-model.yml
- group: design
  href: https://artifacts.apis.io/doi/errors/doi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/doi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/doi/conformance/doi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doi-conformance.yml
- group: other
  href: https://artifacts.apis.io/doi/hosts/doi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doi-hosts.yml
- group: build
  href: https://artifacts.apis.io/doi/integrations/doi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/doi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/doi/vendors/doi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doi-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.doi.gov/oha/bfs/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.doi.gov/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.doi.gov/news/newsroom
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.doi.gov/developer
- group: other
  href: https://artifacts.apis.io/doi/capabilities/doi-capability-edges.yml
  title: Department of Interior Business Capability Map
  type: CapabilityMap
  url: capabilities/doi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/doi/agentic-access/doi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/doi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/doi/security/doi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/doi/authentication/doi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.doi.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.doi.gov/ocio/customers/web-services
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/usgs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/department-of-the-interior
- group: company
  title: ''
  type: Blog
  url: https://www.doi.gov/blog
- group: other
  title: ''
  type: X
  url: https://twitter.com/interior
- group: commercial
  href: https://artifacts.apis.io/doi/plans/doi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/doi/rate-limits/doi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/doi/finops/doi-finops.yml
  title: ''
  type: FinOps
  url: finops/doi-finops.yml
coverage:
  checked: '2026-12-08'
  detail: OpenAPI endpoints returned 403 missing API key on developer.nps.gov and 404 on api.waterdata.usgs.gov, indicating authentication is required.
  evidence:
  - status: 403
    url: https://developer.nps.gov/openapi.json
  - status: 404
    url: https://api.waterdata.usgs.gov/openapi.json
  reason: auth-required
  state: gated
created: '2026-06-13'
description: The U.S. Department of the Interior (DOI) manages and conserves federal lands and natural resources across America. DOI's bureaus and offices provide REST APIs and data services covering national park information, water resources, earthquake data, mineral resources, geospatial federal land boundaries, and wildlife data. Key API providers include the National Park Service (NPS), the U.S. Geological Survey (USGS), and the Bureau of Land Management (BLM).
examples:
- key_count: 4
  name: Earthquake Example
  slug: earthquake-example
- key_count: 4
  name: Park Example
  slug: park-example
- key_count: 3
  name: Usgs Water Collections Example
  slug: usgs-water-collections-example
- key_count: 3
  name: Usgs Water Error Example
  slug: usgs-water-error-example
- key_count: 3
  name: Usgs Water Monitoring Location Example
  slug: usgs-water-monitoring-location-example
finops:
- has_sources: false
  method: generated
  name: Department of Interior Finops
  primary_unit: ''
  service_category: ''
  slug: doi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/doi.png
json_schemas:
- name: Error
  property_count: 1
  slug: doi-usgs-water-Error
- name: Queryable
  property_count: 6
  slug: doi-usgs-water-queryable
- name: Queryables
  property_count: 1
  slug: doi-usgs-water-queryables
- name: Tilematrixsetlink
  property_count: 2
  slug: doi-usgs-water-tilematrixsetlink
- name: Tiles
  property_count: 2
  slug: doi-usgs-water-tiles
- name: USGS Earthquake Feature
  property_count: 4
  slug: earthquake-feature
- name: National Park
  property_count: 16
  slug: nps-park
jsonld:
- class_count: 10
  name: Doi Context
  property_count: 40
  slug: doi-context
layout: provider
modified: '2026-06-13'
name: Department of Interior
nav: Providers
network: true
overview: 'Department of Interior publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 78 APIs, including Agency Codes API, Altitude Datums API, Aquifer Codes API, and 75 more. Tagged areas include Federal Government, National Parks, Federal Lands, Water Resources, and Wildlife.


  The Department of Interior catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Department of Interior''s developer surface includes documentation, support, authentication, engineering blog, and 26 more developer resources.'
plans:
- name: Department of Interior Plans Pricing
  plan_count: 3
  slug: doi-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 6
  name: Department of Interior Rate Limits
  slug: doi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Department of Interior — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: doi-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Department of Interior API Rules
  rule_count: 69
  severity_counts:
    error: 47
    hint: 0
    info: 7
    warn: 15
  slug: doi-rules
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.58
      facet: regulatory
      mean: 13.3
      score: 17.2
      weight: 0.15
    base: 44.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.79
  coverage:
    artifact_dirs: 29
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 73.7
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 42.0
      total: 69
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/doi/doi-2026-06-20T180128.png
security:
- kind: authentication
  name: Department of Interior Authentication
  slug: doi-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Department of Interior Domain Security
  slug: doi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: doi-combined-metadata-retrieve
  slug: doi-combined-metadata-retrieve
  url: https://artifacts.apis.io/doi/skills/doi-combined-metadata-retrieve.md
- name: doi-field-measurements-retrieve
  slug: doi-field-measurements-retrieve
  url: https://artifacts.apis.io/doi/skills/doi-field-measurements-retrieve.md
- name: doi-get-channel-measurements
  slug: doi-get-channel-measurements
  url: https://artifacts.apis.io/doi/skills/doi-get-channel-measurements.md
- name: doi-latest-field-measurements-fetch
  slug: doi-latest-field-measurements-fetch
  url: https://artifacts.apis.io/doi/skills/doi-latest-field-measurements-fetch.md
- name: doi-monitoring-locations-list
  slug: doi-monitoring-locations-list
  url: https://artifacts.apis.io/doi/skills/doi-monitoring-locations-list.md
slug: doi
tags:
- Federal Government
- National Parks
- Federal Lands
- Water Resources
- Wildlife
- Minerals
- Geospatial
- Geology
- Native American Affairs
- Public Lands
website: https://www.doi.gov/
---
