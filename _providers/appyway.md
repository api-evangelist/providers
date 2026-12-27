---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 69
  human_in_the_loop: 0
  name: AppyWay Agentic Access
  operation_count: 88
  slug: appyway-agentic-access
  summary_line: 88 operations · 69 acting
api_count: 4
apis:
- baseURL: https://api.appyway.com/v1/explorer
  baseurl_source: declared
  description: The Authorities API from AppyWay — 7 operation(s) for authorities.
  name: AppyWay Authorities API
  phrasing_intents:
  - id: post-fetchauthoritybyid
    intent: Look up an authority by ID
    question: How do I get the details of one authority when I know its ID?
  - id: post-findauthorityidsbyviewport
    intent: Find authority IDs in a viewport
    question: Which authorities are at least partly inside a given map viewport?
  - id: get-authorities-getall
    intent: List basic authority information
    question: What basic information is available for every authority I can access?
  - id: get-authorities-getfullbyslug
    intent: Get full authority info by slug
    question: Where are the full restrictions documents for an authority?
  - id: post-fetchallauthorities
    intent: Fetch basic authority info for all
    question: Can I fetch the basic authority information for every authority I can access in one call?
  - id: post-fetchfullauthoritybyslug
    intent: Fetch basic authority info by slug
    question: Can I get the basic authority information for a slug without the full restrictions?
  - id: post-fetchfullauthorityinfobyslug
    intent: Get document locations for an authority's full restrictions
    question: Which URLs point to the full restriction documents for a given authority slug?
  phrasing_ops: 7
  slug: appyway-authorities-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The AuthorityTypes API from AppyWay — 1 operation(s) for authoritytypes.
  name: AppyWay AuthorityTypes API
  phrasing_intents:
  - id: post-fetchallauthoritytypes
    intent: List all authority types
    question: What types of authorities exist in AppyWay?
  phrasing_ops: 1
  slug: appyway-authoritytypes-api
- baseURL: https://api.appyway.com/v1/availability-realtime
  baseurl_source: declared
  description: The Availability API from AppyWay — 1 operation(s) for availability.
  name: AppyWay Availability API
  phrasing_intents:
  - id: post-queries-fetchavailabilitybyentityids
    intent: Get real-time availability for entities
    question: How do I check real-time parking or road availability for a list of locations?
  phrasing_ops: 1
  slug: appyway-availability-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The BaseMaps API from AppyWay — 1 operation(s) for basemaps.
  name: AppyWay BaseMaps API
  phrasing_intents:
  - id: post-fetchallbasemaps
    intent: List base maps and supported countries
    question: Which base maps are available and for which countries?
  phrasing_ops: 1
  slug: appyway-basemaps-api
- baseURL: https://api.appyway.com/v1/explorer
  baseurl_source: declared
  description: The Bulk API from AppyWay — 1 operation(s) for bulk.
  name: AppyWay Bulk API
  phrasing_intents:
  - id: post-fetchentitiesbyids
    intent: Fetch several entities by ID
    question: How do I fetch a batch of parking or EV charging entities by their IDs?
  phrasing_ops: 1
  slug: appyway-bulk-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The Countries API from AppyWay — 3 operation(s) for countries.
  name: AppyWay Countries API
  phrasing_intents:
  - id: post-changecountryspecialdays
    intent: Set a country's special days
    question: How do I change the special days for a country?
  - id: post-fetchallcountries
    intent: List all supported countries
    question: Which countries does AppyWay support?
  - id: post-fetchcountrybyid
    intent: Get a country by id
    question: How do I look up a country by its id?
  phrasing_ops: 3
  slug: appyway-countries-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The EntitlementTypes API from AppyWay — 1 operation(s) for entitlementtypes.
  name: AppyWay EntitlementTypes API
  phrasing_intents:
  - id: post-fetchallentitlementtypes
    intent: List entitlement types
    question: What entitlement types are available for access control?
  phrasing_ops: 1
  slug: appyway-entitlementtypes-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The ExceptionTypes API from AppyWay — 1 operation(s) for exceptiontypes.
  name: AppyWay ExceptionTypes API
  phrasing_intents:
  - id: post-fetchallexceptiontypes
    intent: List all exception types
    question: What exception types are available for parking and traffic exceptions?
  phrasing_ops: 1
  slug: appyway-exceptiontypes-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The ExemptionTimeTypes API from AppyWay — 1 operation(s) for exemptiontimetypes.
  name: AppyWay ExemptionTimeTypes API
  phrasing_intents:
  - id: post-fetchallexemptiontimetypes
    intent: List exemption time types
    question: What kinds of exemption time types exist for parking?
  phrasing_ops: 1
  slug: appyway-exemptiontimetypes-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The ExemptionTypes API from AppyWay — 1 operation(s) for exemptiontypes.
  name: AppyWay ExemptionTypes API
  phrasing_intents:
  - id: post-fetchallexemptiontypes
    intent: List all exemption types
    question: What kinds of parking exemptions exist?
  phrasing_ops: 1
  slug: appyway-exemptiontypes-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The FacilityTypes API from AppyWay — 1 operation(s) for facilitytypes.
  name: AppyWay FacilityTypes API
  phrasing_intents:
  - id: post-fetchallfacilitytypes
    intent: List all facility types
    question: What facility types are available for parking and traffic facilities?
  phrasing_ops: 1
  slug: appyway-facilitytypes-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The FuelTypes API from AppyWay — 1 operation(s) for fueltypes.
  name: AppyWay FuelTypes API
  phrasing_intents:
  - id: post-fetchallfueltypes
    intent: List all fuel types
    question: What fuel types are available for vehicles in AppyWay?
  phrasing_ops: 1
  slug: appyway-fueltypes-api
- baseURL: https://api.appyway.com/v1/traffic-data
  baseurl_source: declared
  description: The GIS API from AppyWay — 4 operation(s) for gis.
  name: AppyWay GIS API
  phrasing_intents:
  - id: get-exportauthoritymovingrestrictionsbyid-authorityid-geojson
    intent: Export an authority's moving restrictions as GeoJSON
    question: Can I get the moving restrictions of a local authority as a GeoJSON file?
  - id: get-exportauthorityrestrictionsbyid-authorityid-geojson
    intent: Export an authority's static restrictions as GeoJSON
    question: Can I export static parking and loading restrictions for an authority as GeoJSON?
  - id: get-exportauthorityrestrictionsbyslug-slug-geojson
    intent: Download a traffic authority's restrictions as GeoJSON
    question: How do I get the moving restrictions of a traffic authority as a GeoJSON file?
  - id: get-wfs
    intent: Run a Web Feature Service query
    question: Can I run a Web Feature Service query against the traffic data API?
  phrasing_ops: 4
  slug: appyway-gis-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The MovingExceptionTypes API from AppyWay — 1 operation(s) for movingexceptiontypes.
  name: AppyWay MovingExceptionTypes API
  phrasing_intents:
  - id: post-fetchallmovingexceptiontypes
    intent: List moving exception types
    question: What kinds of moving exceptions can I report on a moving permit?
  phrasing_ops: 1
  slug: appyway-movingexceptiontypes-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The MovingRestrictionTypes API from AppyWay — 1 operation(s) for movingrestrictiontypes.
  name: AppyWay MovingRestrictionTypes API
  phrasing_intents:
  - id: post-fetchallmovingrestrictiontypes
    intent: List moving restriction types
    question: What kinds of moving restrictions exist?
  phrasing_ops: 1
  slug: appyway-movingrestrictiontypes-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The NoteVisibilityTypes API from AppyWay — 1 operation(s) for notevisibilitytypes.
  name: AppyWay NoteVisibilityTypes API
  phrasing_intents:
  - id: post-fetchallnotevisibilitytypes
    intent: List note visibility types
    question: What note visibility types are available for notes?
  phrasing_ops: 1
  slug: appyway-notevisibilitytypes-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The OffStreetRestrictionTypes API from AppyWay — 1 operation(s) for offstreetrestrictiontypes.
  name: AppyWay OffStreetRestrictionTypes API
  phrasing_intents:
  - id: post-fetchalloffstreetrestrictiontypes
    intent: List off-street restriction types
    question: What kinds of off-street parking restrictions exist?
  phrasing_ops: 1
  slug: appyway-offstreetrestrictiontypes-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The OnStreetParkingTypes API from AppyWay — 1 operation(s) for onstreetparkingtypes.
  name: AppyWay OnStreetParkingTypes API
  phrasing_intents:
  - id: post-fetchallonstreetparkingtypes
    intent: List on-street parking types
    question: What kinds of on-street parking types exist?
  phrasing_ops: 1
  slug: appyway-onstreetparkingtypes-api
- baseURL: https://api.appyway.com/v1/explorer
  baseurl_source: declared
  description: The Parking API from AppyWay — 11 operation(s) for parking.
  name: AppyWay Parking API
  phrasing_intents:
  - id: post-fetcheventdatesbyid
    intent: List event dates for a parking entity
    question: What events are scheduled at a parking facility?
  - id: post-fetchoperatinghoursbyid
    intent: Get operating hours for a parking entity
    question: What are the opening hours of a parking facility?
  - id: post-fetchoperatinghoursbyids
    intent: Get operating hours for several parking entities
    question: Can I fetch hours for a batch of parking facilities at once?
  - id: post-fetchparkingentitybyid
    intent: Get a parking facility's details
    question: What are the details of one parking facility?
  - id: post-fetchparkingquotebyid
    intent: Check parking availability and price for a facility
    question: Is parking allowed at a facility for my visit window, and how much?
  - id: post-fetchparkingquotesbyids
    intent: Check parking availability and price for several facilities
    question: Can I compare parking prices for a list of facilities at once?
  - id: post-fetchpaymentprovidersbyparkingentityid
    intent: List payment providers for a parking facility
    question: Which payment methods does a parking facility accept?
  - id: post-findparkingentitiesbycentreandviewportsize
    intent: Find parking facilities in a square area
    question: Which parking facilities are near a point within a square radius?
  phrasing_ops: 11
  slug: appyway-parking-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The PermittedVehicles API from AppyWay — 1 operation(s) for permittedvehicles.
  name: AppyWay PermittedVehicles API
  phrasing_intents:
  - id: post-fetchallpermittedvehicles
    intent: List permitted vehicles and moving restrictions
    question: Which vehicles are permitted to move in a given area?
  phrasing_ops: 1
  slug: appyway-permittedvehicles-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The PermitTypes API from AppyWay — 1 operation(s) for permittypes.
  name: AppyWay PermitTypes API
  phrasing_intents:
  - id: post-fetchallpermittypes
    intent: List all permit types
    question: What permit types are available for parking and traffic permits?
  phrasing_ops: 1
  slug: appyway-permittypes-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The Regions API from AppyWay — 3 operation(s) for regions.
  name: AppyWay Regions API
  phrasing_intents:
  - id: post-changeregionvenues
    intent: Change the venues of a region
    question: How do I move a venue into a different region?
  - id: post-fetchallregions
    intent: List all supported country regions
    question: Which country regions does AppyWay support?
  - id: post-fetchregionbyid
    intent: Get a country region by id
    question: How do I look up one region by its id?
  phrasing_ops: 3
  slug: appyway-regions-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The RestrictionTypes API from AppyWay — 1 operation(s) for restrictiontypes.
  name: AppyWay RestrictionTypes API
  phrasing_intents:
  - id: post-fetchallrestrictiontypes
    intent: List all restriction types
    question: What restriction types are available for parking and traffic rules?
  phrasing_ops: 1
  slug: appyway-restrictiontypes-api
- baseURL: https://api.appyway.com/v1/availability-realtime
  baseurl_source: contract
  description: The Status API from AppyWay — 1 operation(s) for status.
  name: AppyWay Status API
  phrasing_intents:
  - id: get-ping
    intent: Ping the availability service
    question: Is the availability realtime service up?
  phrasing_ops: 1
  slug: appyway-status-api
- baseURL: https://api.appyway.com/v1/explorer
  baseurl_source: declared
  description: The Zones API from AppyWay — 3 operation(s) for zones.
  name: AppyWay Zones API
  phrasing_intents:
  - id: post-fetchzonebyid
    intent: Get a parking zone by ID
    question: How do I look up one parking zone by its ID?
  - id: post-fetchzonedefaultrulesbyid
    intent: Get default parking rules for a zone
    question: What are the default parking rules for a zone over a time window?
  - id: post-findzonedefaultrulesbyviewport
    intent: Find default rules for zones in a viewport
    question: Which parking zones have default rules that apply within a bounding box?
  phrasing_ops: 3
  slug: appyway-zones-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: declared
  description: The ZoneTypes API from AppyWay — 1 operation(s) for zonetypes.
  name: AppyWay ZoneTypes API
  phrasing_intents:
  - id: post-fetchallzonetypes
    intent: List all zone types
    question: What zone types are available for parking zones?
  phrasing_ops: 1
  slug: appyway-zonetypes-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: contract
  description: The Activity Types API from AppyWay — 1 operation(s) for activity types.
  name: AppyWay Activity Types API
  phrasing_intents:
  - id: post-fetchallactivitytypes
    intent: List all activity types
    question: What activity types exist for parking and traffic events?
  phrasing_ops: 1
  slug: appyway-activity-types-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: contract
  description: The Payment Methods API from AppyWay — 1 operation(s) for payment methods.
  name: AppyWay Payment Methods API
  phrasing_intents:
  - id: post-fetchallpaymentmethods
    intent: List supported payment methods
    question: Which payment methods does AppyWay support?
  phrasing_ops: 1
  slug: appyway-payment-methods-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: contract
  description: The Payment Providers API from AppyWay — 1 operation(s) for payment providers.
  name: AppyWay Payment Providers API
  phrasing_intents:
  - id: post-fetchallpaymentproviders
    intent: List supported payment providers
    question: Which payment providers can I accept in my AppyWay app?
  phrasing_ops: 1
  slug: appyway-payment-providers-api
- baseURL: https://api.appyway.com/v1/reference
  baseurl_source: contract
  description: The Vehicle Types API from AppyWay — 1 operation(s) for vehicle types.
  name: AppyWay Vehicle Types API
  phrasing_intents:
  - id: post-fetchallvehicletypes
    intent: List all vehicle types
    question: What vehicle types are supported for parking and mobility?
  phrasing_ops: 1
  slug: appyway-vehicle-types-api
artifact_total: 133
collections:
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes API
  slug: open-appyway-activitytypes-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes Authorities API
  slug: open-appyway-authorities-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes AuthorityTypes API
  slug: open-appyway-authoritytypes-api
- collection_type: open
  name: AppyWay RealTime ActivityTypes Availability API
  slug: open-appyway-availability-api
- collection_type: open
  name: AppyWay Availability RealTime API
  slug: open-appyway-availability-realtime-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes BaseMaps API
  slug: open-appyway-basemaps-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes Bulk API
  slug: open-appyway-bulk-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes Countries API
  slug: open-appyway-countries-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes EntitlementTypes API
  slug: open-appyway-entitlementtypes-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes ExceptionTypes API
  slug: open-appyway-exceptiontypes-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes ExemptionTimeTypes API
  slug: open-appyway-exemptiontimetypes-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes ExemptionTypes API
  slug: open-appyway-exemptiontypes-api
- collection_type: open
  name: AppyWay Explorer API
  slug: open-appyway-explorer-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes FacilityTypes API
  slug: open-appyway-facilitytypes-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes FuelTypes API
  slug: open-appyway-fueltypes-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes GIS API
  slug: open-appyway-gis-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes MovingExceptionTypes API
  slug: open-appyway-movingexceptiontypes-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes MovingRestrictionTypes API
  slug: open-appyway-movingrestrictiontypes-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes NoteVisibilityTypes API
  slug: open-appyway-notevisibilitytypes-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes OffStreetRestrictionTypes API
  slug: open-appyway-offstreetrestrictiontypes-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes OnStreetParkingTypes API
  slug: open-appyway-onstreetparkingtypes-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes Parking API
  slug: open-appyway-parking-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes PaymentMethods API
  slug: open-appyway-paymentmethods-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes PaymentProviders API
  slug: open-appyway-paymentproviders-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes PermittedVehicles API
  slug: open-appyway-permittedvehicles-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes PermitTypes API
  slug: open-appyway-permittypes-api
- collection_type: open
  name: AppyWay Platform API
  slug: open-appyway-platform-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes Regions API
  slug: open-appyway-regions-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes RestrictionTypes API
  slug: open-appyway-restrictiontypes-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes Status API
  slug: open-appyway-status-api
- collection_type: open
  name: AppyWay Traffic Data API
  slug: open-appyway-traffic-data-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes VehicleTypes API
  slug: open-appyway-vehicletypes-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes Zones API
  slug: open-appyway-zones-api
- collection_type: open
  name: AppyWay Availability RealTime ActivityTypes ZoneTypes API
  slug: open-appyway-zonetypes-api
- collection_type: open
  name: AppyWay Availability RealTime API
  slug: open-availability-realtime-api
- collection_type: open
  name: AppyWay Explorer API
  slug: open-explorer-api
- collection_type: open
  name: AppyWay Traffic Data API
  slug: open-traffic-data-api
common:
- group: commercial
  href: https://artifacts.apis.io/appyway/plans/appyway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appyway-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/appyway/finops/appyway-finops.yml
  title: ''
  type: FinOps
  url: finops/appyway-finops.yml
- group: other
  href: https://artifacts.apis.io/appyway/overlays/appyway-activitytypes-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/appyway-activitytypes-overlay.yaml
- group: other
  href: https://artifacts.apis.io/appyway/overlays/appyway-paymentmethods-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/appyway-paymentmethods-overlay.yaml
- group: other
  href: https://artifacts.apis.io/appyway/overlays/appyway-paymentproviders-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/appyway-paymentproviders-overlay.yaml
- group: other
  href: https://artifacts.apis.io/appyway/overlays/appyway-vehicletypes-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/appyway-vehicletypes-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://appyway.com/
- group: other
  href: https://artifacts.apis.io/appyway/capabilities/appyway-capability-edges.yml
  title: AppyWay Business Capability Map
  type: CapabilityMap
  url: capabilities/appyway-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/appyway/agentic-access/appyway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/appyway-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/appyway/security/appyway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appyway-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/appyway/authentication/appyway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appyway-authentication.yml
- group: auth
  href: https://artifacts.apis.io/appyway/scopes/appyway-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/appyway-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/YellowLineParking
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/appyway
- group: company
  title: AppyWay | Blog - Latest Mobility, Parking & Appy News
  type: Blog
  url: https://appyway.com/blog/
- group: other
  title: '[IN-PERSON WORKSHOP] Empowering stakeholders of Londons TMOsAppyWay'
  type: Events
  url: https://appyway.com/london-council-workshop-oct-22/
- group: other
  title: AppyWay | Case Studies on Mobility, Parking & Kerbside Data
  type: CaseStudies
  url: https://appyway.com/case-studies/
- group: operate
  title: AppyWay | Press - Latest News & AppyWays Press Kit
  type: PressReleases
  url: https://appyway.com/press/
- group: learn
  title: Resources Hub | eBooks, Webinars & more on Mobility & Traffic | AppyWay
  type: Webinars
  url: https://appyway.com/resources/#webinars
- group: company
  title: Appyway - Our partners - AppyWay
  type: Partners
  url: https://appyway.com/partnerships/
- group: auth
  title: Authentication | Appyway Platform
  type: Authentication
  url: https://docs.appyway.com/docs/public-docs/50055c042f423-authentication
- group: operate
  title: Rate Limiting | Appyway Platform
  type: RateLimits
  url: https://docs.appyway.com/docs/public-docs/319adf4695d05-rate-limiting
- group: build
  title: ''
  type: Integrations
  url: https://appyway.com/integrations
- group: agent
  href: https://artifacts.apis.io/appyway/well-known/appyway-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/appyway-well-known.yml
- group: build
  href: https://artifacts.apis.io/appyway/packages/appyway-packages.yml
  title: ''
  type: Packages
  url: packages/appyway-packages.yml
- group: agent
  href: https://artifacts.apis.io/appyway/mcp/appyway-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/appyway-mcp.yml
- group: agent
  href: https://artifacts.apis.io/appyway/llms/appyway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appyway-llms.txt
- group: design
  href: https://artifacts.apis.io/appyway/conformance/appyway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appyway-conformance.yml
- group: design
  href: https://artifacts.apis.io/appyway/errors/appyway-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/appyway-problem-types.yml
- group: design
  href: https://artifacts.apis.io/appyway/lifecycle/appyway-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/appyway-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/appyway/conventions/appyway-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appyway-conventions.yml
- group: operate
  href: https://artifacts.apis.io/appyway/changelog/appyway-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/appyway-changelog.yml
- group: design
  href: https://artifacts.apis.io/appyway/components/appyway-components.yml
  title: ''
  type: Components
  url: components/appyway-components.yml
- group: design
  href: https://artifacts.apis.io/appyway/data-model/appyway-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appyway-data-model.yml
- group: start
  href: https://artifacts.apis.io/appyway/sandbox/appyway-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/appyway-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/appyway/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/appyway/rate-limits/appyway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appyway-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/appyway/collections/AppyWay-YlpExplorerApi-v1.postman_collection.json
  title: ''
  type: Postman
  url: collections/AppyWay-YlpExplorerApi-v1.postman_collection.json
- group: build
  href: https://artifacts.apis.io/appyway/collections/AppyWay-YlpReferenceApi-v1.postman_collection.json
  title: ''
  type: Postman
  url: collections/AppyWay-YlpReferenceApi-v1.postman_collection.json
- group: build
  href: https://artifacts.apis.io/appyway/collections/AppyWay-YlpCmsDataApi-v1.postman_collection.json
  title: ''
  type: Postman
  url: collections/AppyWay-YlpCmsDataApi-v1.postman_collection.json
- group: build
  href: https://artifacts.apis.io/appyway/collections/AppyWay-YlpAvailabilityRealTimeApi-v1.postman_collection.json
  title: ''
  type: Postman
  url: collections/AppyWay-YlpAvailabilityRealTimeApi-v1.postman_collection.json
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/YellowLineParking/Public-Api-Specs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.appyway.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.appyway.com/docs/public-docs/f19a03a1ac8f5-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.appyway.com/docs/public-docs/6465709b0f811-getting-started
- group: operate
  title: ''
  type: Support
  url: https://appyway.com/get-in-touch-support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appyway.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/appyway/privacy/appyway-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appyway-privacy-policy.yml
created: '2025-02-08'
description: AppyWay leverages innovative technology to transform outdated parking systems and urban mobility infrastructure. By providing real-time data and insights, they enable cities and businesses to optimize traffic flow, reduce congestion, and improve access to parking. Through their smart parking solutions, AppyWay simplifies the parking experience for drivers while also helping to create more sustainable and efficient urban environments.
examples:
- key_count: 9
  name: Parking Availability Example
  slug: parking-availability-example
finops:
- has_sources: true
  method: derived
  name: AppyWay Finops
  primary_unit: ''
  service_category: ''
  slug: appyway-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/appyway.png
json_schemas:
- name: AuthorityIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-authority-iread-only-collection-ok-response
- name: AuthorityListResult
  property_count: 2
  slug: appyway-authority-list-result
- name: AuthoritySnapshotInfoDocOkResponse
  property_count: 2
  slug: appyway-authority-snapshot-info-doc-ok-response
- name: AuthorityTypeIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-authority-type-iread-only-collection-ok-response
- name: BaseMapIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-base-map-iread-only-collection-ok-response
- name: ChangeCountrySpecialDaysCommand
  property_count: 2
  slug: appyway-change-country-special-days-command
- name: ChangeRegionVenuesCommand
  property_count: 2
  slug: appyway-change-region-venues-command
- name: CountryIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-country-iread-only-collection-ok-response
- name: CountryOkResponse
  property_count: 2
  slug: appyway-country-ok-response
- name: EntitlementTypeIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-entitlement-type-iread-only-collection-ok-response
- name: ExceptionTypeIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-exception-type-iread-only-collection-ok-response
- name: ExemptionTimeTypeIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-exemption-time-type-iread-only-collection-ok-response
- name: ExemptionTypeIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-exemption-type-iread-only-collection-ok-response
- name: FacilityTypeIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-facility-type-iread-only-collection-ok-response
- name: FetchCountryByIdQuery
  property_count: 1
  slug: appyway-fetch-country-by-id-query
- name: FetchEntitiesByIdsQuery
  property_count: 2
  slug: appyway-fetch-entities-by-ids-query
- name: FetchFullAuthorityBySlugQuery
  property_count: 1
  slug: appyway-fetch-full-authority-by-slug-query
- name: FetchFullAuthorityInfoBySlugQuery
  property_count: 2
  slug: appyway-fetch-full-authority-info-by-slug-query
- name: FetchOperatingHoursByIdQuery
  property_count: 9
  slug: appyway-fetch-operating-hours-by-id-query
- name: FetchOperatingHoursByIdsQuery
  property_count: 9
  slug: appyway-fetch-operating-hours-by-ids-query
- name: FetchRegionByIdQuery
  property_count: 1
  slug: appyway-fetch-region-by-id-query
- name: FetchZoneByIdQuery
  property_count: 1
  slug: appyway-fetch-zone-by-id-query
- name: FetchZoneDefaultRulesByIdQuery
  property_count: 5
  slug: appyway-fetch-zone-default-rules-by-id-query
- name: FindAuthorityIdsByViewportQuery
  property_count: 1
  slug: appyway-find-authority-ids-by-viewport-query
- name: FindParkingEntitiesByCentreAndViewportSizeQuery
  property_count: 6
  slug: appyway-find-parking-entities-by-centre-and-viewport-size-query
- name: FindParkingEntitiesByViewportQuery
  property_count: 5
  slug: appyway-find-parking-entities-by-viewport-query
- name: FindParkingQuotesByCentreAndViewportSizeQuery
  property_count: 8
  slug: appyway-find-parking-quotes-by-centre-and-viewport-size-query
- name: FindParkingQuotesByViewportQuery
  property_count: 7
  slug: appyway-find-parking-quotes-by-viewport-query
- name: FindZoneDefaultRulesByViewportQuery
  property_count: 6
  slug: appyway-find-zone-default-rules-by-viewport-query
- name: FuelTypeIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-fuel-type-iread-only-collection-ok-response
- name: GeoJsonExportStreamResultOkResponse
  property_count: 2
  slug: appyway-geo-json-export-stream-result-ok-response
- name: MapEntitiesResponseOkResponse
  property_count: 2
  slug: appyway-map-entities-response-ok-response
- name: MovingExceptionTypeIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-moving-exception-type-iread-only-collection-ok-response
- name: MovingRestrictionTypeIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-moving-restriction-type-iread-only-collection-ok-response
- name: NoteVisibilityTypeIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-note-visibility-type-iread-only-collection-ok-response
- name: OnStreetParkingTypeIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-on-street-parking-type-iread-only-collection-ok-response
- name: PaymentMethodIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-payment-method-iread-only-collection-ok-response
- name: PaymentProviderIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-payment-provider-iread-only-collection-ok-response
- name: PermitTypeIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-permit-type-iread-only-collection-ok-response
- name: PermittedVehicleIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-permitted-vehicle-iread-only-collection-ok-response
- name: RegionIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-region-iread-only-collection-ok-response
- name: RegionOkResponse
  property_count: 2
  slug: appyway-region-ok-response
- name: RestrictionTypeIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-restriction-type-iread-only-collection-ok-response
- name: StringOkResponse
  property_count: 2
  slug: appyway-string-ok-response
- name: VehicleTypeIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-vehicle-type-iread-only-collection-ok-response
- name: WfsStreamActionResultOkResponse
  property_count: 2
  slug: appyway-wfs-stream-action-result-ok-response
- name: ZoneDefaultRulesResultOkResponse
  property_count: 2
  slug: appyway-zone-default-rules-result-ok-response
- name: ZoneOkResponse
  property_count: 2
  slug: appyway-zone-ok-response
- name: ZoneSearchResponseOkResponse
  property_count: 2
  slug: appyway-zone-search-response-ok-response
- name: ZoneTypeIReadOnlyCollectionOkResponse
  property_count: 2
  slug: appyway-zone-type-iread-only-collection-ok-response
- name: ParkingAvailability
  property_count: 9
  slug: parking-availability
json_structures:
- name: Parking Availability Structure
  property_count: 0
  slug: parking-availability-structure
jsonld:
- class_count: 11
  name: Appyway Context
  property_count: 0
  slug: appyway-context
layout: provider
modified: '2026-09-04'
name: AppyWay
nav: Providers
network: true
overview: 'AppyWay publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Authorities API, AuthorityTypes API, Availability API, and 27 more. Tagged areas include Parking, Traffic, Urban Mobility, Smart Cities, and EV Charging.


  The AppyWay catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  AppyWay''s developer surface includes authentication, engineering blog, changelog, sandbox, API reference, getting-started guide, support, and 41 more developer resources.'
plans:
- name: AppyWay Plans Pricing
  plan_count: 1
  slug: appyway-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: AppyWay Rate Limits
  slug: appyway-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: AppyWay — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: appyway-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: AppyWay API Rules
  rule_count: 26
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 17
  slug: appyway-spectral-rules
scopes:
- name: AppyWay Scopes
  scope_count: 0
  slug: appyway-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 13.2
      score: 21.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.58
  coverage:
    artifact_dirs: 41
    catalog_earned: 82.0
    catalog_earned_first_party: 16.0
    catalog_gap: 33.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 45.5
    contract_quality: 68.9
    developer_ergonomics: 65.7
    discoverability: 73.2
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 16.7
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/appyway/appyway-2026-06-20T172339.png
security:
- kind: authentication
  name: AppyWay Authentication
  slug: appyway-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: AppyWay Domain Security
  slug: appyway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: appyway-check-realtime-availability
  slug: appyway-check-realtime-availability
  url: https://artifacts.apis.io/appyway/skills/appyway-check-realtime-availability.md
- name: appyway-extract-authority-restrictions
  slug: appyway-extract-authority-restrictions
  url: https://artifacts.apis.io/appyway/skills/appyway-extract-authority-restrictions.md
- name: appyway-find-parking-nearby
  slug: appyway-find-parking-nearby
  url: https://artifacts.apis.io/appyway/skills/appyway-find-parking-nearby.md
slug: appyway
tags:
- Parking
- Traffic
- Urban Mobility
- Smart Cities
- EV Charging
website: https://appyway.com/
---
