---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Precisely APIs Agentic Access
  operation_count: 113
  slug: precisely-apis-agentic-access
  summary_line: 113 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Addresses API from Precisely APIs — 4 operation(s) for addresses.
  name: Precisely APIs Addresses API
  phrasing_intents:
  - id: getAddressesCountbyBoundary
    intent: Count addresses within a custom boundary
    question: How many addresses fall inside a custom polygon or drive-time circle?
  - id: getAddressesbyBoundary
    intent: List addresses within a custom boundary
    question: What valid addresses lie inside a custom polygon I draw?
  - id: getAddressesCountByBoundaryName
    intent: Count addresses by city, zip or neighborhood name
    question: How many addresses are in a given zip code or neighborhood?
  - id: getAddressesbyBoundaryName
    intent: List addresses by city, zip or neighborhood name
    question: What addresses are in a particular zip code?
  phrasing_ops: 4
  slug: precisely-apis-addresses-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Ahj API from Precisely APIs — 3 operation(s) for ahj.
  name: Precisely APIs Ahj API
  phrasing_intents:
  - id: getAHJPlusPSAPByLocation
    intent: Find the PSAP and AHJ for a location
    question: Which PSAP and local fire and police AHJ should I contact for a location?
  - id: getAHJPlusPSAPByAddress
    intent: Find PSAP and AHJ contacts for a street address
    question: How do I find the 911 answering point that covers a street address?
  - id: searchByFccId
    intent: Find the PSAP and AHJ for an FCC ID
    question: Which PSAP and AHJ is an FCC ID associated with?
  phrasing_ops: 3
  slug: precisely-apis-ahj-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Crime API from Precisely APIs — 2 operation(s) for crime.
  name: Precisely APIs Crime API
  phrasing_intents:
  - id: getCrimeRiskByLocation
    intent: Get crime risk for a coordinate
    question: How safe is a neighborhood at a latitude and longitude?
  - id: getCrimeRiskByLocationBatch
    intent: Batch get crime risk for coordinates
    question: Can I get crime risk for a list of coordinates in one request?
  - id: getCrimeRiskByAddress
    intent: Get crime risk for an address
    question: What is the crime risk for a given address?
  - id: getCrimeRiskByAddressBatch
    intent: Get crime risk for a list of addresses
    question: How do I pull local crime indexes for several addresses at once?
  phrasing_ops: 4
  slug: precisely-apis-crime-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Earthquake API from Precisely APIs — 2 operation(s) for earthquake.
  name: Precisely APIs Earthquake API
  phrasing_intents:
  - id: getEarthquakeRiskByLocation
    intent: Get earthquake risk for a coordinate
    question: How many earthquakes of each Richter magnitude hit a given latitude and longitude?
  - id: getEarthquakeRiskByLocationBatch
    intent: Batch-get earthquake risk for coordinates
    question: Can I check earthquake risk for many locations at once from coordinates?
  - id: getEarthquakeRiskByAddress
    intent: Get earthquake counts for a street address
    question: How many earthquakes has a given street address experienced historically?
  - id: getEarthquakeRiskByAddressBatch
    intent: Get earthquake risk for many addresses at once
    question: Can I check earthquake risk for a whole list of street addresses in one request?
  phrasing_ops: 4
  slug: precisely-apis-earthquake-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Earthquakehistory API from Precisely APIs — 1 operation(s) for earthquakehistory.
  name: Precisely APIs Earthquakehistory API
  phrasing_intents:
  - id: getEarthquakeHistory
    intent: Get earthquake history for a postcode
    question: What historical earthquakes have hit a UK postcode?
  phrasing_ops: 1
  slug: precisely-apis-earthquakehistory-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Fire API from Precisely APIs — 4 operation(s) for fire.
  name: Precisely APIs Fire API
  phrasing_intents:
  - id: getFireRiskByLocation
    intent: Get fire risk for a coordinate
    question: What is the fire risk at a given latitude and longitude?
  - id: getFireRiskByLocationBatch
    intent: Get fire risk for many coordinates
    question: Can I check fire risk for a list of addresses or coordinates in one request?
  - id: getFireRiskByAddress
    intent: Get fire risk for an address
    question: What fire risk does a given address face?
  - id: getFireRiskByAddressBatch
    intent: Get fire risk for a batch of addresses (v1)
    question: Can I check fire risk scores for several addresses in one request, v1?
  - id: getFireRiskV2ByLocation
    intent: Get wildfire risk for a map coordinate
    question: What wildfire risk types apply to a spot given only its latitude and longitude?
  - id: getFireRiskV2ByLocationBatch
    intent: Get fire risk for a batch of coordinates (v2)
    question: Can I compute fire risk for many coordinates at once, v2?
  - id: getFireRiskV2ByAddress
    intent: Get fire risk for an address (v2)
    question: What fire risk does a house address carry, v2?
  - id: getFireRiskV2ByAddressBatch
    intent: Get fire risk for one or more street addresses
    question: Can I send a whole list of street addresses and get fire risk for each one back?
  phrasing_ops: 8
  slug: precisely-apis-fire-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Firehistory API from Precisely APIs — 2 operation(s) for firehistory.
  name: Precisely APIs Firehistory API
  phrasing_intents:
  - id: getFireHistory
    intent: Get fire history for a postcode
    question: What fires have happened near a postcode in the last year?
  - id: getFireHistoryV2
    intent: Get fire history for a postcode (v2)
    question: Is there a v2 endpoint for fire history by postcode?
  phrasing_ops: 2
  slug: precisely-apis-firehistory-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Firestation API from Precisely APIs — 2 operation(s) for firestation.
  name: Precisely APIs Firestation API
  phrasing_intents:
  - id: getFireStationByLocation
    intent: Find the nearest fire stations to a coordinate
    question: How far is the nearest fire station from a given latitude and longitude?
  - id: getFireStationByAddress
    intent: Find the nearest fire station to an address
    question: Which fire station is closest to a given address?
  phrasing_ops: 2
  slug: precisely-apis-firestation-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Flood API from Precisely APIs — 2 operation(s) for flood.
  name: Precisely APIs Flood API
  phrasing_intents:
  - id: getFloodRiskByLocation
    intent: Get flood risk for a coordinate
    question: What flood zone is a given latitude and longitude in?
  - id: getFloodRiskByLocationBatch
    intent: Batch get flood risk for coordinates
    question: Can I check flood risk for many coordinates in one request?
  - id: getFloodRiskByAddress
    intent: Get flood risk for an address
    question: What flood zone is a given address in?
  - id: getFloodRiskByAddressBatch
    intent: Look up flood risk for addresses
    question: What flood zones and base flood elevations apply to a list of addresses?
  phrasing_ops: 4
  slug: precisely-apis-flood-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Geocode API from Precisely APIs — 4 operation(s) for geocode.
  name: Precisely APIs Geocode API
  phrasing_intents:
  - id: reverseGeocode
    intent: Reverse geocode a coordinate to an address
    question: How do I turn latitude and longitude into a street address?
  - id: reverseGeocodBatch
    intent: Reverse geocode a batch of coordinates
    question: Can I reverse geocode many coordinates in one request?
  - id: geocode
    intent: Geocode an address to coordinates
    question: How do I get latitude and longitude for an address?
  - id: geocodeBatch
    intent: Geocode a batch of addresses
    question: Can I geocode many addresses in one request?
  - id: keyLookup
    intent: Look up an address by PreciselyID
    question: How do I find the address behind a PreciselyID?
  - id: keyLookupBatch
    intent: Look up addresses by Precisely ID
    question: How do I reverse geocode Precisely IDs to addresses?
  - id: getPBKey
    intent: Get a PreciselyID for an address
    question: How do I get the PreciselyID for a given address?
  - id: getPBKeys
    intent: Get PreciselyIDs for a batch of addresses
    question: Can I get PreciselyIDs for many addresses in one request?
  phrasing_ops: 8
  slug: precisely-apis-geocode-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Geolocation API from Precisely APIs — 2 operation(s) for geolocation.
  name: Precisely APIs Geolocation API
  phrasing_intents:
  - id: getLocationByIPAddress
    intent: Geolocate a device by IP address
    question: How do I find the location of a device from its IP address?
  - id: getLocationByWiFiAccessPoint
    intent: Geolocate a device by WiFi access point
    question: How do I find a device's location from its WiFi MAC address?
  phrasing_ops: 2
  slug: precisely-apis-geolocation-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Getcitystateprovince API from Precisely APIs — 1 operation(s) for getcitystateprovince.
  name: Precisely APIs Getcitystateprovince API
  phrasing_intents:
  - id: GetCityStateProvince
    intent: Look up city and state for a postal code
    question: Which U.S. city and state match a given postal code?
  phrasing_ops: 1
  slug: precisely-apis-getcitystateprovince-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Getpostalcodes API from Precisely APIs — 1 operation(s) for getpostalcodes.
  name: Precisely APIs Getpostalcodes API
  phrasing_intents:
  - id: GetPostalCodes
    intent: Look up U.S. postal codes for a city
    question: Which U.S. zip codes match a city name?
  phrasing_ops: 1
  slug: precisely-apis-getpostalcodes-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Intersection API from Precisely APIs — 2 operation(s) for intersection.
  name: Precisely APIs Intersection API
  phrasing_intents:
  - id: getIntersectionByLocation
    intent: Find the nearest intersection to a coordinate
    question: Which two roads meet closest to a given latitude and longitude?
  - id: getIntersectionByAddress
    intent: Find the nearest intersection to a street address
    question: What is the closest intersection to a street address I have?
  phrasing_ops: 2
  slug: precisely-apis-intersection-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Locations API from Precisely APIs — 2 operation(s) for locations.
  name: Precisely APIs Locations API
  phrasing_intents:
  - id: searchV2
    intent: Autocomplete a place name
    question: How do I get place suggestions as I type an address?
  - id: listLocations
    intent: List places matching a search
    question: How do I get a list of places that match a search text?
  phrasing_ops: 2
  slug: precisely-apis-locations-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Place API from Precisely APIs — 1 operation(s) for place.
  name: Precisely APIs Place API
  phrasing_intents:
  - id: getPlaceByLocation
    intent: Find the neighborhood around a location
    question: Which neighborhood is nearest to a given latitude and longitude?
  phrasing_ops: 1
  slug: precisely-apis-place-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Places API from Precisely APIs — 9 operation(s) for places.
  name: Precisely APIs Places API
  phrasing_intents:
  - id: getPOIsCount
    intent: Count POIs within a boundary
    question: How many points of interest are inside a polygon I draw?
  - id: getPOIsByGeometry
    intent: List POIs within a boundary
    question: Which points of interest fall inside a polygon I define?
  - id: getPOIById
    intent: Get one point of interest by ID
    question: What are the details of a single POI when I have its ID?
  - id: getPOIsByLocation
    intent: Find POIs near a coordinate
    question: What points of interest are near a latitude and longitude?
  - id: getPOIsByArea
    intent: Find POIs in a city or postcode
    question: Which points of interest are in a given city or postal code?
  - id: getPOIsByAddress
    intent: Find points of interest near a street address
    question: What places are around a street address I have?
  - id: poisAutocomplete
    intent: Autocomplete POI names
    question: How do I suggest POI names as a user types?
  - id: getSICMetadata
    intent: Look up SIC industry classification codes
    question: What do the standard industrial classification codes mean?
  phrasing_ops: 9
  slug: precisely-apis-places-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Properties API from Precisely APIs — 4 operation(s) for properties.
  name: Precisely APIs Properties API
  phrasing_intents:
  - id: getPropertyAttributesByAddress
    intent: Get property attributes by address
    question: What attributes can I get for a property from its address?
  - id: getPropertyAttributesByAddressBatch
    intent: Look up property attributes for many addresses
    question: Can I get property attributes for a list of addresses in one request?
  - id: getParcelBoundaryByLocation
    intent: Get a property parcel boundary from coordinates
    question: What is the property parcel boundary around a latitude and longitude?
  - id: getParcelBoundaryByAddress
    intent: Get a property parcel boundary from an address
    question: How do I get the parcel boundary around a property by its address?
  - id: getParcelBoundaryByPreciselyID
    intent: Get a property parcel boundary from a Precisely ID
    question: Can I look up a parcel boundary using a Precisely ID?
  phrasing_ops: 5
  slug: precisely-apis-properties-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Psap API from Precisely APIs — 2 operation(s) for psap.
  name: Precisely APIs Psap API
  phrasing_intents:
  - id: getPSAPByLocation
    intent: Find the local PSAP for a location
    question: Which 911 dispatch center answers for a given latitude and longitude?
  - id: getPSAPByAddress
    intent: Find a local PSAP by address
    question: Which 911 public safety answering point answers for an address?
  phrasing_ops: 2
  slug: precisely-apis-psap-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Ratecenter API from Precisely APIs — 2 operation(s) for ratecenter.
  name: Precisely APIs Ratecenter API
  phrasing_intents:
  - id: getRateCenterByLocation
    intent: Find the local phone carrier for a coordinate
    question: Which incumbent local exchange carrier serves a given latitude and longitude?
  - id: getRateCenterByAddress
    intent: Find incumbent carriers for an address
    question: Which incumbent local exchange carrier serves a given address?
  phrasing_ops: 2
  slug: precisely-apis-ratecenter-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Routing API from Precisely APIs — 4 operation(s) for routing.
  name: Precisely APIs Routing API
  phrasing_intents:
  - id: getTravelCostMatrixByLocation
    intent: Get travel times and distances between locations
    question: How long does it take to drive between a set of start and end points?
  - id: getTravelCostMatrixByAddress
    intent: Calculate travel cost matrix between addresses
    question: How do I get travel distances and times from a list of addresses to another list, for several modes of transport?
  - id: getRouteByLocation
    intent: Get point-to-point travel directions by coordinates
    question: How do I get turn-by-turn directions between two coordinates?
  - id: getRouteByAddress
    intent: Get driving directions between street addresses
    question: How do I get travel directions between two street addresses without looking up coordinates first?
  phrasing_ops: 4
  slug: precisely-apis-routing-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The School API from Precisely APIs — 1 operation(s) for school.
  name: Precisely APIs School API
  phrasing_intents:
  - id: getSchoolsByAddress
    intent: Find schools near an address
    question: Which schools are near a given address?
  phrasing_ops: 1
  slug: precisely-apis-school-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Segmentation API from Precisely APIs — 7 operation(s) for segmentation.
  name: Precisely APIs Segmentation API
  phrasing_intents:
  - id: getDemographicsAdvanced
    intent: Get advanced demographics for a geometry
    question: Can I get aggregated demographics for a travel time or distance boundary?
  - id: getSegmentationByLocation
    intent: Get lifestyle segmentation for a location
    question: What lifestyle characteristics do households have around a given latitude and longitude?
  - id: getSegmentationByAddress
    intent: Get lifestyle segmentation for a street address
    question: What do households at a specific street address look like in terms of family status and children?
  - id: getDemographicsByLocation
    intent: Get demographic details for a location
    question: What age, ethnicity and income demographics are found around a latitude and longitude?
  - id: getDemographicsByBoundaryIds
    intent: Get demographics for census boundary IDs
    question: Can I look up demographics by census boundary ID?
  - id: getDemographicsByAddress
    intent: Get demographic profiles by address
    question: What age, income and ethnic groups live at a location?
  - id: getDemographicsBasic
    intent: Get basic demographics within a radius
    question: Can I get basic demographics within a radius around an address?
  phrasing_ops: 7
  slug: precisely-apis-segmentation-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Select API from Precisely APIs — 1 operation(s) for select.
  name: Precisely APIs Select API
  phrasing_intents:
  - id: listSelect
    intent: Suggest Select addresses
    question: Can I get Select suggestions for an address?
  phrasing_ops: 1
  slug: precisely-apis-select-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Shoreline API from Precisely APIs — 2 operation(s) for shoreline.
  name: Precisely APIs Shoreline API
  phrasing_intents:
  - id: getDistanceToCoastByLocation
    intent: Get distance to water bodies from a coordinate
    question: How far is the nearest river or lake from a given latitude and longitude?
  - id: getDistanceToCoastByLocationBatch
    intent: Get distances to water bodies from many coordinates
    question: Can I batch lookup distances to water bodies from a list of coordinates?
  - id: getDistanceToCoastByAddress
    intent: Find the nearest water body to an address
    question: How far is the nearest river or lake to an address?
  - id: getDistanceToCoastByAddressBatch
    intent: Find nearest water bodies for many addresses
    question: Can I get flood hazard distances for a list of addresses at once?
  phrasing_ops: 4
  slug: precisely-apis-shoreline-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Speedlimit API from Precisely APIs — 1 operation(s) for speedlimit.
  name: Precisely APIs Speedlimit API
  phrasing_intents:
  - id: getNearestSpeedLimit
    intent: Find the posted speed limit for a path
    question: What is the posted speed limit on the road segment a path snaps to?
  phrasing_ops: 1
  slug: precisely-apis-speedlimit-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Tax API from Precisely APIs — 2 operation(s) for tax.
  name: Precisely APIs Tax API
  phrasing_intents:
  - id: getSpecificTaxByLocation
    intent: Calculate local tax for a location
    question: What local sales tax applies at a latitude and longitude?
  - id: getBatchTaxByLocation
    intent: Calculate local tax for many locations
    question: Can I calculate tax for a list of coordinates in one request?
  - id: getSpecificTaxByAddress
    intent: Calculate tax for an address
    question: What sales tax applies to a purchase at a specific address?
  - id: getBatchTaxByAddress
    intent: Calculate local tax for many addresses
    question: Can I calculate tax for a list of addresses in one request?
  phrasing_ops: 4
  slug: precisely-apis-tax-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Taxdistrict API from Precisely APIs — 1 operation(s) for taxdistrict.
  name: Precisely APIs Taxdistrict API
  phrasing_intents:
  - id: getIPDTaxByAddress
    intent: Get IPD tax rates for an address
    question: What IPD tax rate applies to a given address?
  - id: getIPDTaxByAddressBatch
    intent: Get IPD tax rates for many addresses
    question: Can I look up IPD tax rates for a list of addresses in one request?
  phrasing_ops: 2
  slug: precisely-apis-taxdistrict-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Timezone API from Precisely APIs — 2 operation(s) for timezone.
  name: Precisely APIs Timezone API
  phrasing_intents:
  - id: getTimezoneByLocation
    intent: Get the local time zone for a coordinate
    question: What time zone is a given latitude and longitude in at a specific time?
  - id: getBatchTimezoneByLocation
    intent: Look up time zones for many coordinates at once
    question: Can I get time zones for a batch of latitude and longitude pairs in one request?
  - id: getTimezoneByAddress
    intent: Find the local time at an address
    question: What time zone is a given address in at a given moment?
  - id: getTimezoneByAddressBatch
    intent: Look up time zones for many addresses at once
    question: Can I get time zones for a batch of addresses in one request?
  phrasing_ops: 4
  slug: precisely-apis-timezone-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Validateemailaddress API from Precisely APIs — 1 operation(s) for validateemailaddress.
  name: Precisely APIs Validateemailaddress API
  phrasing_intents:
  - id: ValidateEmailAddress
    intent: Check whether an email address can receive mail
    question: Can I confirm an email address is deliverable before sending mail?
  phrasing_ops: 1
  slug: precisely-apis-validateemailaddress-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Validatemailingaddress API from Precisely APIs — 1 operation(s) for validatemailingaddress.
  name: Precisely APIs Validatemailingaddress API
  phrasing_intents:
  - id: ValidateMailingAddress
    intent: Validate a mailing address
    question: How do I check whether a mailing address is valid and standard?
  phrasing_ops: 1
  slug: precisely-apis-validatemailingaddress-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Validatemailingaddresspremium API from Precisely APIs — 1 operation(s) for validatemailingaddresspremium.
  name: Precisely APIs Validatemailingaddresspremium API
  phrasing_intents:
  - id: ValidateMailingAddressPremium
    intent: Validate a mailing address with premium data
    question: Can I validate a mailing address against premium data sources?
  phrasing_ops: 1
  slug: precisely-apis-validatemailingaddresspremium-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Validatemailingaddresspro API from Precisely APIs — 1 operation(s) for validatemailingaddresspro.
  name: Precisely APIs Validatemailingaddresspro API
  phrasing_intents:
  - id: ValidateMailingAddressPro
    intent: Validate a mailing address with enhanced detail
    question: Can I validate a mailing address against additional databases for more detail?
  phrasing_ops: 1
  slug: precisely-apis-validatemailingaddresspro-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Validatemailingaddressuscan API from Precisely APIs — 1 operation(s) for validatemailingaddressuscan.
  name: Precisely APIs Validatemailingaddressuscan API
  phrasing_intents:
  - id: ValidateMailingAddressUSCAN
    intent: Validate a US or Canadian mailing address
    question: Is this US or Canadian address valid and deliverable?
  phrasing_ops: 1
  slug: precisely-apis-validatemailingaddressuscan-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Validatephonenumber API from Precisely APIs — 1 operation(s) for validatephonenumber.
  name: Precisely APIs Validatephonenumber API
  phrasing_intents:
  - id: validatephonenumber
    intent: Verify a phone number
    question: Is this phone number a landline or a wireless number?
  phrasing_ops: 1
  slug: precisely-apis-validatephonenumber-api
- baseURL: https://api.precisely.com
  baseurl_source: spec
  description: The Zones API from Precisely APIs — 6 operation(s) for zones.
  name: Precisely APIs Zones API
  phrasing_intents:
  - id: getPOIBoundaryByLocation
    intent: Get POI boundaries around a coordinate
    question: Which points of interest fall within a radius of a latitude and longitude?
  - id: getPOIBoundaryByLocationBatch
    intent: Batch-get POI boundaries around coordinates
    question: Can I request POI boundaries for many locations in one request?
  - id: getPOIBoundaryByAddress
    intent: Get POI boundaries around an address
    question: Which points of interest are near a given address?
  - id: getPOIBoundaryByAddressBatch
    intent: Get POI boundaries for addresses
    question: How do I get point-of-interest boundaries for a batch of addresses?
  - id: getTravelBoundaryByTime
    intent: Get a travel-time boundary around a point
    question: How far can I drive from a location in a given number of minutes?
  - id: getTravelBoundaryByDistance
    intent: Get a travel-distance boundary around a point
    question: What area can I reach by car within a given distance?
  - id: getBasicBoundaryByLocation
    intent: Get a circular buffer around a coordinate
    question: Can I get a circular zone around a latitude and longitude?
  - id: getBasicBoundaryByAddress
    intent: Get a basic boundary around an address
    question: What basic boundary zone is around a given address?
  phrasing_ops: 8
  slug: precisely-apis-zones-api
- baseURL: https://api.precisely.com
  baseurl_source: declared
  description: The Tax Rate API from Precisely APIs, for tax rate.
  name: Precisely APIs Tax Rate API
  phrasing_intents:
  - id: getSpecificTaxRateByLocation
    intent: Get tax rates for a location
    question: What sales tax applies to a point at a latitude and longitude?
  - id: getBatchTaxRateByLocation
    intent: Get tax rates for several locations
    question: Can I get tax rates for a batch of coordinates in one request?
  - id: getSpecificTaxRateByAddress
    intent: Get tax rates for an address
    question: What tax rates apply to a specific street address?
  - id: getBatchTaxRateByAddress
    intent: Get tax rates for addresses in a batch
    question: Can I get tax rates for a list of addresses at once?
  phrasing_ops: 4
  slug: precisely-apis-tax-rate-api
artifact_total: 224
collections:
- collection_type: open
  name: Precisely APIs Address API
  slug: open-precisely-apis-address-api
- collection_type: open
  name: Precisely APIs Address  Verification  Service API
  slug: open-precisely-apis-address-verification-service-api
- collection_type: open
  name: Precisely APIs Addresses API
  slug: open-precisely-apis-addresses-api
- collection_type: open
  name: Precisely APIs Addresses  Service. API
  slug: open-precisely-apis-addresses-service-api
- collection_type: open
  name: Precisely APIs Advanced API
  slug: open-precisely-apis-advanced-api
- collection_type: open
  name: Precisely APIs Ahj API
  slug: open-precisely-apis-ahj-api
- collection_type: open
  name: Precisely APIs Attributes API
  slug: open-precisely-apis-attributes-api
- collection_type: open
  name: Precisely APIs Autocomplete API
  slug: open-precisely-apis-autocomplete-api
- collection_type: open
  name: Precisely APIs Basic API
  slug: open-precisely-apis-basic-api
- collection_type: open
  name: Precisely APIs Bundles API
  slug: open-precisely-apis-bundles-api
- collection_type: open
  name: Precisely APIs Byaddress API
  slug: open-precisely-apis-byaddress-api
- collection_type: open
  name: Precisely APIs Byarea API
  slug: open-precisely-apis-byarea-api
- collection_type: open
  name: Precisely APIs Byboundary API
  slug: open-precisely-apis-byboundary-api
- collection_type: open
  name: Precisely APIs Byboundaryids API
  slug: open-precisely-apis-byboundaryids-api
- collection_type: open
  name: Precisely APIs Byboundaryname API
  slug: open-precisely-apis-byboundaryname-api
- collection_type: open
  name: Precisely APIs Bydistance API
  slug: open-precisely-apis-bydistance-api
- collection_type: open
  name: Precisely APIs Byfccid API
  slug: open-precisely-apis-byfccid-api
- collection_type: open
  name: Precisely APIs Bylocation API
  slug: open-precisely-apis-bylocation-api
- collection_type: open
  name: Precisely APIs Byprecisely API
  slug: open-precisely-apis-byprecisely-api
- collection_type: open
  name: Precisely APIs Categories API
  slug: open-precisely-apis-categories-api
- collection_type: open
  name: Precisely APIs Crime API
  slug: open-precisely-apis-crime-api
- collection_type: open
  name: Precisely APIs Demographics  Service API
  slug: open-precisely-apis-demographics-service-api
- collection_type: open
  name: Precisely APIs Earthquake API
  slug: open-precisely-apis-earthquake-api
- collection_type: open
  name: Precisely APIs Earthquakehistory API
  slug: open-precisely-apis-earthquakehistory-api
- collection_type: open
  name: Precisely APIs Email  Verification  Service API
  slug: open-precisely-apis-email-verification-service-api
- collection_type: open
  name: Precisely APIs Fire API
  slug: open-precisely-apis-fire-api
- collection_type: open
  name: Precisely APIs Firehistory API
  slug: open-precisely-apis-firehistory-api
- collection_type: open
  name: Precisely APIs Firestation API
  slug: open-precisely-apis-firestation-api
- collection_type: open
  name: Precisely APIs Flood API
  slug: open-precisely-apis-flood-api
- collection_type: open
  name: Precisely APIs Geocode API
  slug: open-precisely-apis-geocode-api
- collection_type: open
  name: Precisely APIs Geocode  Service API
  slug: open-precisely-apis-geocode-service-api
- collection_type: open
  name: Precisely APIs Geolocation API
  slug: open-precisely-apis-geolocation-api
- collection_type: open
  name: Precisely APIs Geolocation  Service API
  slug: open-precisely-apis-geolocation-service-api
- collection_type: open
  name: Precisely APIs Getcitystateprovince API
  slug: open-precisely-apis-getcitystateprovince-api
- collection_type: open
  name: Precisely APIs Getpostalcodes API
  slug: open-precisely-apis-getpostalcodes-api
- collection_type: open
  name: Precisely APIs Intersection API
  slug: open-precisely-apis-intersection-api
- collection_type: open
  name: Precisely APIs Key API
  slug: open-precisely-apis-key-api
- collection_type: open
  name: Precisely APIs Local  Tax  Service API
  slug: open-precisely-apis-local-tax-service-api
- collection_type: open
  name: Precisely APIs Location API
  slug: open-precisely-apis-location-api
- collection_type: open
  name: Precisely APIs Locations API
  slug: open-precisely-apis-locations-api
- collection_type: open
  name: Precisely APIs Metadata API
  slug: open-precisely-apis-metadata-api
- collection_type: open
  name: Precisely APIs Neighborhoods  Service. API
  slug: open-precisely-apis-neighborhoods-service-api
- collection_type: open
  name: Precisely APIs P S A P/911  Service API
  slug: open-precisely-apis-p-s-a-p-911-service-api
- collection_type: open
  name: Precisely APIs Phone  Verification  Service API
  slug: open-precisely-apis-phone-verification-service-api
- collection_type: open
  name: Precisely APIs Place API
  slug: open-precisely-apis-place-api
- collection_type: open
  name: Precisely APIs Places API
  slug: open-precisely-apis-places-api
- collection_type: open
  name: Precisely APIs Places  Service. API
  slug: open-precisely-apis-places-service-api
- collection_type: open
  name: Precisely APIs Properties API
  slug: open-precisely-apis-properties-api
- collection_type: open
  name: Precisely APIs Property  Information  Service API
  slug: open-precisely-apis-property-information-service-api
- collection_type: open
  name: Precisely APIs Psap API
  slug: open-precisely-apis-psap-api
- collection_type: open
  name: Precisely APIs Ratecenter API
  slug: open-precisely-apis-ratecenter-api
- collection_type: open
  name: Precisely APIs Rates API
  slug: open-precisely-apis-rates-api
- collection_type: open
  name: Precisely APIs Reverse API
  slug: open-precisely-apis-reverse-api
- collection_type: open
  name: Precisely APIs Risks  Service API
  slug: open-precisely-apis-risks-service-api
- collection_type: open
  name: Precisely APIs Route API
  slug: open-precisely-apis-route-api
- collection_type: open
  name: Precisely APIs Routing API
  slug: open-precisely-apis-routing-api
- collection_type: open
  name: Precisely APIs Routing  Service API
  slug: open-precisely-apis-routing-service-api
- collection_type: open
  name: Precisely APIs School API
  slug: open-precisely-apis-school-api
- collection_type: open
  name: Precisely APIs Schools  Service API
  slug: open-precisely-apis-schools-service-api
- collection_type: open
  name: Precisely APIs Segmentation API
  slug: open-precisely-apis-segmentation-api
- collection_type: open
  name: Precisely APIs Select API
  slug: open-precisely-apis-select-api
- collection_type: open
  name: Precisely APIs Shoreline API
  slug: open-precisely-apis-shoreline-api
- collection_type: open
  name: Precisely APIs Sic API
  slug: open-precisely-apis-sic-api
- collection_type: open
  name: Precisely APIs Speedlimit API
  slug: open-precisely-apis-speedlimit-api
- collection_type: open
  name: Precisely APIs Streets  Service API
  slug: open-precisely-apis-streets-service-api
- collection_type: open
  name: Precisely APIs Tax API
  slug: open-precisely-apis-tax-api
- collection_type: open
  name: Precisely APIs Taxdistrict API
  slug: open-precisely-apis-taxdistrict-api
- collection_type: open
  name: Precisely APIs Taxes API
  slug: open-precisely-apis-taxes-api
- collection_type: open
  name: Precisely APIs Taxrate API
  slug: open-precisely-apis-taxrate-api
- collection_type: open
  name: Precisely APIs Telecomm  Info  Service API
  slug: open-precisely-apis-telecomm-info-service-api
- collection_type: open
  name: Precisely APIs Time  Zone  Service API
  slug: open-precisely-apis-time-zone-service-api
- collection_type: open
  name: Precisely APIs Timezone API
  slug: open-precisely-apis-timezone-api
- collection_type: open
  name: Precisely APIs Type API
  slug: open-precisely-apis-type-api
- collection_type: open
  name: Precisely APIs Validateemailaddress API
  slug: open-precisely-apis-validateemailaddress-api
- collection_type: open
  name: Precisely APIs Validatemailingaddress API
  slug: open-precisely-apis-validatemailingaddress-api
- collection_type: open
  name: Precisely APIs Validatemailingaddresspremium API
  slug: open-precisely-apis-validatemailingaddresspremium-api
- collection_type: open
  name: Precisely APIs Validatemailingaddresspro API
  slug: open-precisely-apis-validatemailingaddresspro-api
- collection_type: open
  name: Precisely APIs Validatemailingaddressuscan API
  slug: open-precisely-apis-validatemailingaddressuscan-api
- collection_type: open
  name: Precisely APIs Validatephonenumber API
  slug: open-precisely-apis-validatephonenumber-api
- collection_type: open
  name: Precisely APIs Zones API
  slug: open-precisely-apis-zones-api
- collection_type: open
  name: Precisely APIs Zones  Service API
  slug: open-precisely-apis-zones-service-api
common:
- group: agent
  href: https://artifacts.apis.io/precisely-apis/agentic-access/precisely-apis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/precisely-apis-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/precisely-apis/rules/precisely-apis-rules.yml
  title: ''
  type: Spectral
  url: rules/precisely-apis-rules.yml
- group: design
  href: https://artifacts.apis.io/precisely-apis/json-ld/precisely-apis-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/precisely-apis-context.jsonld
- group: design
  href: https://artifacts.apis.io/precisely-apis/vocabulary/precisely-apis-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/precisely-apis-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/precisely-apis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/precisely-apis/data-model/precisely-apis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/precisely-apis-data-model.yml
- group: auth
  href: https://artifacts.apis.io/precisely-apis/authentication/precisely-apis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/precisely-apis-authentication.yml
- group: auth
  href: https://artifacts.apis.io/precisely-apis/scopes/precisely-apis-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/precisely-apis-scopes.yml
- group: design
  href: https://artifacts.apis.io/precisely-apis/errors/precisely-apis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/precisely-apis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/precisely-apis/conformance/precisely-apis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/precisely-apis-conformance.yml
- group: other
  href: https://artifacts.apis.io/precisely-apis/overlays/precisely-apis-addresses-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/precisely-apis-addresses-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/precisely-apis/llms/precisely-apis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/precisely-apis-llms.txt
- group: auth
  href: https://artifacts.apis.io/precisely-apis/well-known/precisely-apis-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/precisely-apis-www-security.txt
- group: auth
  href: https://artifacts.apis.io/precisely-apis/well-known/precisely-apis-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/precisely-apis-status-security.txt
- group: agent
  href: https://artifacts.apis.io/precisely-apis/well-known/precisely-apis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/precisely-apis-well-known.yml
- group: other
  href: https://artifacts.apis.io/precisely-apis/hosts/precisely-apis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/precisely-apis-hosts.yml
- group: build
  href: https://artifacts.apis.io/precisely-apis/integrations/precisely-apis-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/precisely-apis-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/precisely-apis/vendors/precisely-apis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/precisely-apis-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://community.precisely.com/HigherLogic/Security/OIDC/SignIn.aspx
- group: company
  title: ''
  type: Newsroom
  url: https://www.precisely.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.precisely.com/leadership
- group: commercial
  href: https://artifacts.apis.io/precisely-apis/plans/precisely-apis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/precisely-apis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/precisely-apis/rate-limits/precisely-apis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/precisely-apis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/precisely-apis/finops/precisely-apis-finops.yml
  title: ''
  type: FinOps
  url: finops/precisely-apis-finops.yml
- group: other
  href: https://artifacts.apis.io/precisely-apis/capabilities/precisely-apis-capability-edges.yml
  title: Precisely APIs Business Capability Map
  type: CapabilityMap
  url: capabilities/precisely-apis-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/precisely-apis/security/precisely-apis-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/precisely-apis-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/precisely-apis/security/precisely-apis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/precisely-apis-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PreciselyData
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/preciselydata
- group: company
  title: ''
  type: Website
  url: https://developer.precisely.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.precisely.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://docs.precisely.com/docs/sftw/precisely-apis/main/en-us/webhelp/apis/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.precisely.com/docs/sftw/precisely-apis/main/en-us/webhelp/apis/GettingStarted/getting_started.html
- group: build
  title: ''
  type: SDKs
  url: https://docs.precisely.com/docs/sftw/precisely-apis/main/en-us/webhelp/apis/AndroidSDK/android_intro.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.precisely.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.precisely.com/legal/privacy-notices
- group: auth
  title: ''
  type: Trust
  url: https://www.precisely.com/about-us/precisely-trust-center
- group: other
  title: ''
  type: Trademark
  url: https://www.precisely.com/legal/trademarks
- group: other
  title: ''
  type: Glossary
  url: https://www.precisely.com/glossary/
- group: operate
  title: ''
  type: FAQ
  url: https://www.precisely.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.precisely.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.precisely.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.precisely.com/
- group: start
  title: ''
  type: Signup
  url: https://support.precisely.com/login-sign-up/
- group: start
  title: ''
  type: Login
  url: https://support.precisely.com/login-sign-up/
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.precisely.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/precisely-apis/terms/precisely-apis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/precisely-apis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/precisely-apis/privacy/precisely-apis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/precisely-apis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/precisely-apis/compliance/precisely-apis-compliance.yml
  title: ''
  type: Attestations
  url: compliance/precisely-apis-compliance.yml
- group: other
  href: https://artifacts.apis.io/precisely-apis/eligibility/precisely-apis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/precisely-apis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/precisely-apis/ai-preferences/precisely-apis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/precisely-apis-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/precisely-apis/data-license/precisely-apis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/precisely-apis-data-license.yml
created: '2024-11-14'
description: Precisely APIs is a platform that offers a wide range of application programming interfaces (APIs) for developers to integrate geolocation data into their software applications. These APIs provide accurate and up-to-date location information, such as addresses, latitude and longitude coordinates, and map data. Developers can leverage these APIs to enhance the user experience of their applications by implementing geolocation features, such as location tracking, geofencing, and reverse geocoding. Additionally, Precisely APIs offer advanced functionality, such as real-time traffic data, points of interest information, and weather data, to further enrich the user experience.
finops:
- has_sources: true
  method: derived
  name: Precisely APIs Finops
  primary_unit: credits
  service_category: ''
  slug: precisely-apis-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/precisely-apis.png
json_schemas:
- name: AddressesByBoundaryRequest
  property_count: 10
  slug: precisely-apis-addresses-by-boundary-request
- name: addressesCount
  property_count: 1
  slug: precisely-apis-addresses-count
- name: AddressesResponse
  property_count: 3
  slug: precisely-apis-addresses-response
- name: AHJPlusPSAPResponse
  property_count: 3
  slug: precisely-apis-ahjplus-psapresponse
- name: basicBoundary
  property_count: 4
  slug: precisely-apis-basic-boundary
- name: CrimeRiskByAddressBatchRequest
  property_count: 2
  slug: precisely-apis-crime-risk-by-address-batch-request
- name: CrimeRiskByLocationBatchRequest
  property_count: 2
  slug: precisely-apis-crime-risk-by-location-batch-request
- name: CrimeRiskResponseList
  property_count: 1
  slug: precisely-apis-crime-risk-response-list
- name: CrimeRiskResponse
  property_count: 4
  slug: precisely-apis-crime-risk-response
- name: DemographicsAdvancedRequest
  property_count: 3
  slug: precisely-apis-demographics-advanced-request
- name: Demographics
  property_count: 3
  slug: precisely-apis-demographics
- name: DistanceToFloodHazardResponse
  property_count: 1
  slug: precisely-apis-distance-to-flood-hazard-response
- name: earthquakeHistory
  property_count: 4
  slug: precisely-apis-earthquake-history
- name: EarthquakeRiskByAddressRequest
  property_count: 2
  slug: precisely-apis-earthquake-risk-by-address-request
- name: EarthquakeRiskByLocationRequest
  property_count: 2
  slug: precisely-apis-earthquake-risk-by-location-request
- name: EarthquakeRiskResponseList
  property_count: 1
  slug: precisely-apis-earthquake-risk-response-list
- name: EarthquakeRiskResponse
  property_count: 5
  slug: precisely-apis-earthquake-risk-response
- name: FireHistory
  property_count: 3
  slug: precisely-apis-fire-history
- name: FireHistoryV2
  property_count: 3
  slug: precisely-apis-fire-history-v2
- name: FireRiskByAddressRequest
  property_count: 2
  slug: precisely-apis-fire-risk-by-address-request
- name: FireRiskByLocationRequest
  property_count: 2
  slug: precisely-apis-fire-risk-by-location-request
- name: FireRiskResponseList
  property_count: 1
  slug: precisely-apis-fire-risk-response-list
- name: FireRiskResponse
  property_count: 4
  slug: precisely-apis-fire-risk-response
- name: FireRiskV2ResponseList
  property_count: 1
  slug: precisely-apis-fire-risk-v2-response-list
- name: FireRiskV2Response
  property_count: 19
  slug: precisely-apis-fire-risk-v2-response
- name: fireStations
  property_count: 2
  slug: precisely-apis-fire-stations
- name: FloodRiskByAddressRequest
  property_count: 2
  slug: precisely-apis-flood-risk-by-address-request
- name: FloodRiskByLocationRequest
  property_count: 2
  slug: precisely-apis-flood-risk-by-location-request
- name: FloodRiskResponseList
  property_count: 1
  slug: precisely-apis-flood-risk-response-list
- name: FloodRiskResponse
  property_count: 6
  slug: precisely-apis-flood-risk-response
- name: GeoLocationAccessPoint
  property_count: 2
  slug: precisely-apis-geo-location-access-point
- name: GeoLocationIpAddr
  property_count: 3
  slug: precisely-apis-geo-location-ip-addr
- name: GeocodeRequest
  property_count: 3
  slug: precisely-apis-geocode-request
- name: GeocodeServiceResponseList
  property_count: 1
  slug: precisely-apis-geocode-service-response-list
- name: GeocodeServiceResponse
  property_count: 4
  slug: precisely-apis-geocode-service-response
- name: GetCityStateProvinceAPIRequest
  property_count: 2
  slug: precisely-apis-get-city-state-province-apirequest
- name: GetCityStateProvinceAPIResponse
  property_count: 1
  slug: precisely-apis-get-city-state-province-apiresponse
- name: GetPostalCodesAPIRequest
  property_count: 2
  slug: precisely-apis-get-postal-codes-apirequest
- name: GetPostalCodesAPIResponse
  property_count: 1
  slug: precisely-apis-get-postal-codes-apiresponse
- name: IntersectionResponse
  property_count: 2
  slug: precisely-apis-intersection-response
- name: IPDTaxByAddressBatchRequest
  property_count: 2
  slug: precisely-apis-ipdtax-by-address-batch-request
- name: KeyLookupRequest
  property_count: 3
  slug: precisely-apis-key-lookup-request
- name: MetadataResponse
  property_count: 2
  slug: precisely-apis-metadata-response
- name: NeighborhoodsResponse
  property_count: 1
  slug: precisely-apis-neighborhoods-response
- name: ParcelBoundaryV2
  property_count: 10
  slug: precisely-apis-parcel-boundary-v2
- name: PBKeyResponseList
  property_count: 1
  slug: precisely-apis-pbkey-response-list
- name: PhoneVerification
  property_count: 1
  slug: precisely-apis-phone-verification
- name: PlacesResponse
  property_count: 5
  slug: precisely-apis-places-response
- name: poiBoundary
  property_count: 7
  slug: precisely-apis-poi-boundary
- name: PoiCountRequest
  property_count: 9
  slug: precisely-apis-poi-count-request
- name: poiCount
  property_count: 1
  slug: precisely-apis-poi-count
- name: poi
  property_count: 36
  slug: precisely-apis-poi
- name: POIBoundaryAddressRequest
  property_count: 2
  slug: precisely-apis-poiboundary-address-request
- name: POIBoundaryLocationRequest
  property_count: 2
  slug: precisely-apis-poiboundary-location-request
- name: POIBoundaryResponse
  property_count: 1
  slug: precisely-apis-poiboundary-response
- name: POIByGeometryRequest
  property_count: 11
  slug: precisely-apis-poiby-geometry-request
- name: PropertyInfoAddressRequest
  property_count: 2
  slug: precisely-apis-property-info-address-request
- name: PropertyInfoResponse
  property_count: 3
  slug: precisely-apis-property-info-response
- name: PropertyInfoResponses
  property_count: 1
  slug: precisely-apis-property-info-responses
- name: PSAPResponse
  property_count: 11
  slug: precisely-apis-psapresponse
- name: RateCenterResponse
  property_count: 11
  slug: precisely-apis-rate-center-response
- name: ReverseGeocodeRequest
  property_count: 2
  slug: precisely-apis-reverse-geocode-request
- name: RouteResponse
  property_count: 9
  slug: precisely-apis-route-response
- name: SchoolsNearByResponse
  property_count: 3
  slug: precisely-apis-schools-near-by-response
- name: Segmentation
  property_count: 2
  slug: precisely-apis-segmentation
- name: SpeedLimit
  property_count: 9
  slug: precisely-apis-speed-limit
- name: TaxAddressRequest
  property_count: 2
  slug: precisely-apis-tax-address-request
- name: TaxDistrictResponseList
  property_count: 1
  slug: precisely-apis-tax-district-response-list
- name: TaxDistrictResponse
  property_count: 9
  slug: precisely-apis-tax-district-response
- name: TaxLocationRequest
  property_count: 2
  slug: precisely-apis-tax-location-request
- name: TaxRateAddressRequest
  property_count: 2
  slug: precisely-apis-tax-rate-address-request
- name: TaxRateLocationRequest
  property_count: 2
  slug: precisely-apis-tax-rate-location-request
- name: TaxRateResponse
  property_count: 11
  slug: precisely-apis-tax-rate-response
- name: taxResponses
  property_count: 1
  slug: precisely-apis-tax-responses
- name: timezoneAddressRequest
  property_count: 2
  slug: precisely-apis-timezone-address-request
- name: timezoneLocationRequest
  property_count: 1
  slug: precisely-apis-timezone-location-request
- name: TimezoneResponseList
  property_count: 1
  slug: precisely-apis-timezone-response-list
- name: TimezoneResponse
  property_count: 19
  slug: precisely-apis-timezone-response
- name: TravelBoundaries
  property_count: 1
  slug: precisely-apis-travel-boundaries
- name: TravelCostMatrixResponse
  property_count: 1
  slug: precisely-apis-travel-cost-matrix-response
- name: TypeaheadLocations
  property_count: 1
  slug: precisely-apis-typeahead-locations
- name: ValidateEmailAddressAPIRequest
  property_count: 2
  slug: precisely-apis-validate-email-address-apirequest
- name: ValidateEmailAddressAPIResponse
  property_count: 1
  slug: precisely-apis-validate-email-address-apiresponse
- name: ValidateMailingAddressPremiumRequest
  property_count: 2
  slug: precisely-apis-validate-mailing-address-premium-request
- name: ValidateMailingAddressPremiumResponse
  property_count: 1
  slug: precisely-apis-validate-mailing-address-premium-response
- name: ValidateMailingAddressProRequest
  property_count: 2
  slug: precisely-apis-validate-mailing-address-pro-request
- name: ValidateMailingAddressProResponse
  property_count: 1
  slug: precisely-apis-validate-mailing-address-pro-response
- name: ValidateMailingAddressRequest
  property_count: 2
  slug: precisely-apis-validate-mailing-address-request
- name: ValidateMailingAddressResponse
  property_count: 1
  slug: precisely-apis-validate-mailing-address-response
- name: ValidateMailingAddressUSCANAPIRequest
  property_count: 2
  slug: precisely-apis-validate-mailing-address-uscanapirequest
- name: ValidateMailingAddressUSCANAPIResponse
  property_count: 1
  slug: precisely-apis-validate-mailing-address-uscanapiresponse
- name: ValidatePhoneNumberAPIRequest
  property_count: 1
  slug: precisely-apis-validate-phone-number-apirequest
jsonld:
- class_count: 120
  name: Precisely Apis Context
  property_count: 306
  slug: precisely-apis-context
layout: provider
modified: '2026-04-28'
name: Precisely APIs
nav: Providers
network: true
overview: 'Precisely APIs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Addresses API, Ahj API, Crime API, and 34 more. Tagged areas include Geolocation, Address Verification, Geocoding, Demographics, and Location Intelligence.


  The Precisely APIs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Precisely APIs'' developer surface includes authentication, pricing, documentation, getting-started guide, FAQ, engineering blog, support, and 45 more developer resources.'
plans:
- name: Precisely APIs Plans Pricing
  plan_count: 4
  slug: precisely-apis-plans-pricing
- name: Precisely APIs Price Estimates
  plan_count: 0
  slug: precisely-apis-price-estimates
random_paper: 10
rate_limits:
- limit_count: 5
  name: Precisely APIs Rate Limits
  slug: precisely-apis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Precisely APIs API Rules
  rule_count: 70
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 16
  slug: precisely-apis-rules
scopes:
- name: Precisely APIs Scopes
  scope_count: 1
  slug: precisely-apis-scopes
  summary_line: 1 scope · implicit
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.54
      facet: regulatory
      mean: 15.1
      score: 45.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.5
  coverage:
    artifact_dirs: 43
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 39.0
    discoverability: 78.6
    operational_transparency: 35.7
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 37
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/precisely-apis/precisely-apis-2026-06-20T192041.png
security:
- kind: authentication
  name: Precisely APIs Authentication
  slug: precisely-apis-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Precisely APIs Domain Security
  slug: precisely-apis-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Precisely APIs Vulnerability Disclosure
  slug: precisely-apis-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: precisely-apis-addresses-fetch-and-count
  slug: precisely-apis-addresses-fetch-and-count
  url: https://artifacts.apis.io/precisely-apis/skills/precisely-apis-addresses-fetch-and-count.md
- name: precisely-apis-find-pois-by-location
  slug: precisely-apis-find-pois-by-location
  url: https://artifacts.apis.io/precisely-apis/skills/precisely-apis-find-pois-by-location.md
- name: precisely-apis-segmentation-by-address
  slug: precisely-apis-segmentation-by-address
  url: https://artifacts.apis.io/precisely-apis/skills/precisely-apis-segmentation-by-address.md
slug: precisely-apis
tags:
- Geolocation
- Address Verification
- Geocoding
- Demographics
- Location Intelligence
- Geospatial
website: https://developer.precisely.com/
---
