---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Federal Aviation Administration Agentic Access
  operation_count: 51
  slug: faa-agentic-access
  summary_line: 51 operations · 10 acting
api_count: 5
apis:
- description: Notices to Air Missions retrieval API. Probe-confirmed live but gated — an unauthenticated GET returned HTTP 401 with the body {"message":"Unauthorized", "http_status_code":401} on 2026-07-28, while t
  name: FAA NOTAM API
  slug: faa-notam-api
- description: The distribution interface of the FAA's new NOTAM Management Service, the vendor-provided replacement for the legacy United States NOTAM System (USNS) and Federal NOTAM System (FNS). Discovered and ve
  name: FAA NOTAM Management Service (NMS) API
  slug: faa-nms-api
- description: Unauthenticated JSON feed of North Atlantic Track NOTAMs published by the FAA NOTAM Management Service. Each record carries accountability and origin ids, the formatted NOTAM number, ICAO id, location
  name: FAA NMS North Atlantic Track NOTAM Feed
  slug: faa-nms-nat-track-feed
- description: Unauthenticated JSON feed backing the NOTAM Management Service system metrics dashboard — cumulative NOTAMs processed, NMS API onboarded users, NMS API volume of data pulled per day, number of API cal
  name: FAA NMS System Metrics Feed
  slug: faa-nms-metrics-feed
- description: Retrieves designee information from the FAA Data Management System using either a Designee Number or an ODA Key ID. Listed in the api.faa.gov portal under the "Public" category, but the only entrypoin
  name: FAA DMS Lookup API
  slug: faa-dms-lookup-api
- description: The FAA's public data clearinghouse at catalog.data.faa.gov runs CKAN 2.11.4 and exposes the standard CKAN Action API. Verified 2026-07-28 — status_show returned site_title "Federal Aviation Administr
  name: FAA Data Catalog API (CKAN)
  slug: faa-data-catalog-ckan-api
- description: ArcGIS Open Data hub published by "Federal Aviation Administration - AIS" carrying 73 datasets — class airspace, frequencies, runways, navaids, obstacles, VFR and IFR chart tile services. Every featur
  name: FAA Aeronautical Information Services Open Data
  slug: faa-ais-open-data
- description: ArcGIS Open Data hub for unmanned aircraft data — UAS Facility Maps (the LAANC altitude grid), national security UAS flight restrictions, part-time restrictions, FAA-Recognized Identification Areas an
  name: FAA UAS Data Delivery System Open Data
  slug: faa-uas-data-delivery-system
- description: Unauthenticated XML feed of national airspace system status — ground stop programs, ground delay programs, airport closures and arrival/departure delays — as consumed by nasstatus.faa.gov. Verified li
  name: FAA NAS Status Airport Status Information Feed
  slug: faa-nas-status-feed
- description: Unauthenticated JSON list of active Temporary Flight Restrictions, each carrying a NOTAM id, TFR type, ARTCC facility identifier, state and effective description. Verified live 2026-07-28 (HTTP 200, a
  name: FAA Temporary Flight Restriction (TFR) List API
  slug: faa-tfr-api
- baseURL: https://external.apic4e.faa.gov
  baseurl_source: contract
  description: The AirCarrierApi API from Federal Aviation Administration — 4 operation(s) for aircarrierapi.
  name: Federal Aviation Administration Air Carrier API
  phrasing_intents:
  - id: putAirCarrierApiPilot
    intent: Replace a pilot record
    question: How do I update an existing pilot record in the air carrier API?
  - id: postAirCarrierApiPilot
    intent: Add a pilot record
    question: How do I add a new pilot to the air carrier database?
  - id: deleteAirCarrierApiPilot
    intent: Delete a pilot record
    question: How do I remove a pilot record from the air carrier database?
  - id: putAirCarrierApiPilotDataTracking
    intent: Replace a pilot data tracking record
    question: How do I replace a pilot data tracking entry in the Air Carrier API?
  - id: postAirCarrierApiPilotDataTracking
    intent: Create a carrier pilot tracking record
    question: How do I add a new pilot tracking record for my air carrier?
  - id: deleteAirCarrierApiPilotDataTracking
    intent: Delete a carrier pilot tracking record
    question: How do I remove a pilot tracking record from Air Carrier API?
  - id: postAirCarrierApiAcPilotDataSearchRequest
    intent: Submit a pilot data search request
    question: How do I request pilot data from the air carrier database?
  - id: postAirCarrierApiAcPilotDataSearchResponse
    intent: Submit a pilot data search response
    question: How do I send back the results of a pilot data search?
  phrasing_ops: 8
  slug: faa-aircarrierapi-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  description: The Axhsubmitdiscrepancies API from Federal Aviation Administration — 1 operation(s) for axhsubmitdiscrepancies.
  name: Federal Aviation Administration Axhsubmitdiscrepancies API
  phrasing_intents:
  - id: postAxhsubmitdiscrepancies
    intent: Report air carrier discrepancies
    question: How do I report a discrepancy with an air carrier?
  phrasing_ops: 1
  slug: faa-axhsubmitdiscrepancies-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The Coded Instrument Flight Procedures (CIFP) API from Federal Aviation Administration — 2 operation(s) for coded instrument flight procedures (cifp).
  name: Federal Aviation Administration Coded Instrument Flight Procedures (CIFP) API
  phrasing_intents:
  - id: getCIFPRelease
    intent: Get a CIFP chart download link
    question: Where do I download the current CIFP chart zip file?
  - id: getCIFPEdition
    intent: Get the CIFP edition date and number
    question: When does the current CIFP edition go live?
  phrasing_ops: 2
  slug: faa-coded-instrument-flight-procedures-cifp-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The Daily Digital Obstacle File (DDOF) API from Federal Aviation Administration — 2 operation(s) for daily digital obstacle file (ddof).
  name: Federal Aviation Administration Daily Digital Obstacle File (DDOF) API
  phrasing_intents:
  - id: getDDOFRelease
    intent: Get the Daily Digital Obstacle File zip download
    question: Where do I download the latest Daily Digital Obstacle File?
  - id: getDDOFEdition
    intent: Get the Daily Digital Obstacle File edition
    question: Which edition of the Daily Digital Obstacle File is current?
  phrasing_ops: 2
  slug: faa-daily-digital-obstacle-file-ddof-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The Digital Enroute Charts US (DDECUS) API from Federal Aviation Administration — 2 operation(s) for digital enroute charts us (ddecus).
  name: Federal Aviation Administration Digital Enroute Charts US (DDECUS) API
  phrasing_intents:
  - id: getDECRelease
    intent: Get a download link for enroute charts
    question: Where do I download the current enroute chart zip file?
  - id: getDECEdition
    intent: Get CIFP edition dates and numbers
    question: When does the current CIFP edition expire?
  phrasing_ops: 2
  slug: faa-digital-enroute-charts-us-ddecus-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  description: The Digital Enroute Supplement (DERS) API from Federal Aviation Administration — 2 operation(s) for digital enroute supplement (ders).
  name: Federal Aviation Administration Digital Enroute Supplement (DERS) API
  phrasing_intents:
  - id: getDERSRelease
    intent: Get a download link for the enroute supplement
    question: Where do I download the current Digital Enroute Supplement?
  - id: getDERSEdition
    intent: Get enroute supplement edition details
    question: What edition is the enroute supplement on?
  phrasing_ops: 2
  slug: faa-digital-enroute-supplement-ders-api
- baseURL: https://external.apic4e.faa.gov
  baseurl_source: contract
  description: The FAA Airport Status Service API from Federal Aviation Administration — 2 operation(s) for faa airport status service.
  name: Federal Aviation Administration FAA Airport Status Service API
  phrasing_intents:
  - id: getDelays
    intent: Get a delay summary for major US airports
    question: How many flights are delayed across the major US airports right now?
  - id: getAirportStatus
    intent: Get the status of one airport
    question: Is there a delay at a specific airport like JFK or LAX?
  phrasing_ops: 2
  slug: faa-faa-airport-status-service-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The Grand Canyon VFR Chart API from Federal Aviation Administration — 2 operation(s) for grand canyon vfr chart.
  name: Federal Aviation Administration Grand Canyon VFR Chart API
  phrasing_intents:
  - id: getGrandCanyonRelease
    intent: Get the VFR Grand Canyon chart download link
    question: Where do I download the current VFR Grand Canyon chart?
  - id: getGrandCanyonEdition
    intent: Get the VFR Grand Canyon chart edition date
    question: When does the next Grand Canyon VFR chart edition come out?
  phrasing_ops: 2
  slug: faa-grand-canyon-vfr-chart-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The Gulf of Mexico IFR Enroute Chart API from Federal Aviation Administration — 2 operation(s) for gulf of mexico ifr enroute chart.
  name: Federal Aviation Administration Gulf of Mexico IFR Enroute Chart API
  phrasing_intents:
  - id: getGOMRelease
    intent: Get the Gulf of Mexico IFR enroute chart edition
    question: When was the Gulf of Mexico IFR enroute chart last published?
  - id: getGOMEdition
    intent: Get the Gulf of Mexico IFR enroute chart edition
    question: When does the Gulf of Mexico IFR enroute chart expire?
  phrasing_ops: 2
  slug: faa-gulf-of-mexico-ifr-enroute-chart-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The IFR Enroute Charts API from Federal Aviation Administration — 2 operation(s) for ifr enroute charts.
  name: Federal Aviation Administration IFR Enroute Charts API
  phrasing_intents:
  - id: getIFREnrouteRelease
    intent: Get an IFR enroute chart download link
    question: Where can I download the low or high enroute chart for a region?
  - id: getIFREnrouteEdition
    intent: Get an IFR enroute chart edition date
    question: When does the current enroute chart edition expire?
  phrasing_ops: 2
  slug: faa-ifr-enroute-charts-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The IFR Planning Charts API from Federal Aviation Administration — 2 operation(s) for ifr planning charts.
  name: Federal Aviation Administration IFR Planning Charts API
  phrasing_intents:
  - id: getIfrPlanningChart
    intent: Get an IFR planning chart download link
    question: Where do I download the IFR planning chart for a region?
  - id: getIfrPlanningInfo
    intent: Get an IFR planning chart edition date and number
    question: When does the current IFR planning chart edition expire?
  phrasing_ops: 2
  slug: faa-ifr-planning-charts-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The NASR 28 Day Subscription API from Federal Aviation Administration — 2 operation(s) for nasr 28 day subscription.
  name: Federal Aviation Administration NASR 28 Day Subscription API
  phrasing_intents:
  - id: getNASRSubscription
    intent: Download the NASR 28-day subscription file
    question: Where do I download the National Flight Data Center NASR 28-day subscription file?
  - id: getNASREdition
    intent: Look up NASR subscription editions
    question: Which NASR 28-day subscription editions are available?
  phrasing_ops: 2
  slug: faa-nasr-28-day-subscription-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  description: The Oceanic Route Charts API from Federal Aviation Administration — 2 operation(s) for oceanic route charts.
  name: Federal Aviation Administration Oceanic Route Charts API
  phrasing_intents:
  - id: getOceanicRouteChart
    intent: Get an oceanic route chart download link
    question: Where do I download the Pacific Oceanic route chart?
  - id: getOceanicRouteEdition
    intent: Get oceanic route chart edition information
    question: When does the oceanic route chart cycle repeat?
  phrasing_ops: 2
  slug: faa-oceanic-route-charts-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The Sectional Charts API from Federal Aviation Administration — 2 operation(s) for sectional charts.
  name: Federal Aviation Administration Sectional Charts API
  phrasing_intents:
  - id: getSectionalChart
    intent: Download a VFR sectional chart
    question: Where do I download a VFR sectional chart for a city?
  - id: getSectionalInfo
    intent: Get a sectional chart's edition date and number
    question: When does the current sectional chart edition for a city expire?
  phrasing_ops: 2
  slug: faa-sectional-charts-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The Supplement Chart API from Federal Aviation Administration — 2 operation(s) for supplement chart .
  name: Federal Aviation Administration Supplement Chart API
  phrasing_intents:
  - id: getSupplementRelease
    intent: Get Supplement chart download links
    question: Where do I download the Supplement chart for a given edition?
  - id: getSupplementEdition
    intent: Get Supplement chart edition details
    question: What does the Supplement chart edition information include?
  phrasing_ops: 2
  slug: faa-supplement-chart-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The Terminal Area Charts API from Federal Aviation Administration — 2 operation(s) for terminal area charts.
  name: Federal Aviation Administration Terminal Area Charts API
  phrasing_intents:
  - id: getTACRelease
    intent: Download a Terminal Area Chart
    question: Where do I download a VFR Terminal Area Chart for a city?
  - id: getTACEdition
    intent: Look up a Terminal Area Chart's edition info
    question: What edition number and date does the current VFR Terminal Area Chart have for a given city?
  phrasing_ops: 2
  slug: faa-terminal-area-charts-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The US Terminal Procedures Publication (TPP) API from Federal Aviation Administration — 2 operation(s) for us terminal procedures publication (tpp).
  name: Federal Aviation Administration US Terminal Procedures Publication (TPP) API
  phrasing_intents:
  - id: getTPPRelease
    intent: Get download URLs for TPP charts
    question: Where do I download the US Terminal Procedure Publication charts?
  - id: getTPPEdition
    intent: Get the TPP edition cycle
    question: When does the Terminal Procedure Publication release cycle run?
  phrasing_ops: 2
  slug: faa-us-terminal-procedures-publication-tpp-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The US VFR Wall Planning Chart API from Federal Aviation Administration — 2 operation(s) for us vfr wall planning chart.
  name: Federal Aviation Administration US VFR Wall Planning Chart API
  phrasing_intents:
  - id: getProductRelease
    intent: Get a VFR wall planning chart download link
    question: Where do I download the VFR wall planning chart for a given edition and format?
  - id: getProductEdition
    intent: Get the VFR wall planning chart edition
    question: When does the next VFR wall planning chart edition release?
  phrasing_ops: 2
  slug: faa-us-vfr-wall-planning-chart-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The VFR Helicopter Route Chart API from Federal Aviation Administration — 4 operation(s) for vfr helicopter route chart.
  name: Federal Aviation Administration VFR Helicopter Route Chart API
  phrasing_intents:
  - id: getHelicopterRelease
    intent: Get a VFR helicopter route chart
    question: Where do I download the VFR helicopter route chart for a city?
  - id: getGulfCoastRelease
    intent: Get the Gulf Coast helicopter route chart
    question: What is the download link for the Gulf Coast helicopter route chart?
  - id: getGulfCoastEdition
    intent: Get the Gulf Coast VFR helicopter chart edition
    question: When does the Gulf Coast VFR helicopter route chart edition expire?
  - id: getHelicopterEdition
    intent: Get the VFR helicopter route chart edition by city
    question: Which cities does the VFR helicopter route chart cover?
  phrasing_ops: 4
  slug: faa-vfr-helicopter-route-chart-api
- description: The FAA NOTAM API provides access to Notices to Air Missions (NOTAMs), which are time-critical aeronautical information that could affect a pilot's decision to make a flight. The API allows developers
  name: FAA NOTAM
  slug: notam-api
- description: The FAA Airport Status Web Service (ASWS) provides current airport conditions, including delays and ground stops, for major United States airports. Developers can use the service to retrieve real-time
  name: FAA Airport Status
  slug: airport-status
- description: The FAA National Airspace System Resources (NASR) Subscription provides authoritative aeronautical data covering airports, navigation aids, airways, fixes, and special-use airspace on a 28-day publica
  name: FAA NASR Subscription
  slug: nasr-subscription
- description: The FAA Airmen Registry provides downloadable data on certificated pilots and other airmen in the United States, including pilot certificates, ratings, and medical certificates. The dataset supports v
  name: FAA Airmen Registry
  slug: airmen-registry
- description: The FAA Aircraft Registry provides downloadable data on civil aircraft registered in the United States, including registration, ownership, and airworthiness information. The dataset is widely used for
  name: FAA Aircraft Registry
  slug: aircraft-registry
- description: The FAA System Wide Information Management (SWIM) program is a service-oriented information sharing platform that delivers real-time National Airspace System data to authorized consumers. SWIM publish
  name: FAA System Wide Information Management
  slug: swim
- baseURL: https://external-api.faa.gov/notamapi/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The airport-events-controller API from Federal Aviation Administration — 1 operation(s) for airport-events-controller.
  name: Federal Aviation Administration Airport Events Controller API
  phrasing_intents:
  - id: getAirportEvent_1
    intent: Get airport event 1
    question: What does airport event 1 return?
  phrasing_ops: 1
  slug: faa-airport-events-controller-api
- baseURL: https://external-api.faa.gov/notamapi/v1
  baseurl_source: declared
  description: The airport-status-information-controller API from Federal Aviation Administration — 1 operation(s) for airport-status-information-controller.
  name: Federal Aviation Administration Airport Status Information Controller API
  phrasing_intents:
  - id: getAirportStatusInformation
    intent: Get airport status information
    question: What is the current status of a given airport?
  phrasing_ops: 1
  slug: faa-airport-status-information-controller-api
- baseURL: https://external-api.faa.gov/notamapi/v1
  baseurl_source: declared
  description: The analytics-controller API from Federal Aviation Administration — 1 operation(s) for analytics-controller.
  name: Federal Aviation Administration Analytics Controller API
  phrasing_intents:
  - id: metricLog
    intent: Log a custom metric
    question: How do I record a custom metric value for my analytics?
  phrasing_ops: 1
  slug: faa-analytics-controller-api
- baseURL: https://external-api.faa.gov/notamapi/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The artcc-boundary-controller API from Federal Aviation Administration — 1 operation(s) for artcc-boundary-controller.
  name: Federal Aviation Administration Artcc Boundary Controller API
  phrasing_intents:
  - id: getAirportEvent
    intent: Get an airport event
    question: Is there an airport event recorded for a location?
  phrasing_ops: 1
  slug: faa-artcc-boundary-controller-api
- baseURL: https://external-api.faa.gov/notamapi/v1
  baseurl_source: declared
  conformant_ops: 0
  description: 'Air traffic control operations plan from the FAA National Airspace System Status service (nasstatus.faa.gov): returns the Air Traffic Control System Command Center (ATCSCC) daily Operations Plan advis'
  name: Federal Aviation Administration Operations Plan Controller API
  phrasing_intents:
  - id: getOperationsPlan
    intent: Get the daily operations plan
    question: What is the ATCSCC operations plan for today?
  phrasing_ops: 1
  slug: faa-operations-plan-controller-api
- baseURL: https://external-api.faa.gov/notamapi/v1
  baseurl_source: declared
  description: The reset-db-controller API from Federal Aviation Administration — 1 operation(s) for reset-db-controller.
  name: Federal Aviation Administration Reset Db Controller API
  phrasing_intents:
  - id: resetDb
    intent: Reset the test database
    question: How do I wipe the test database clean?
  phrasing_ops: 1
  slug: faa-reset-db-controller-api
artifact_total: 68
asyncapis:
- description: ''
  name: Faa Swim Event Surface
  slug: faa-swim-event-surface
collections:
- collection_type: open
  name: Aeronautic Product Release API
  slug: open-faa-aeronautic-product-release-api
- collection_type: open
  name: PRD Air Carrier API
  slug: open-faa-air-carrier-prd-api
- collection_type: open
  name: Airport Status Web Service
  slug: open-faa-airport-status-web-service
- collection_type: open
  name: sas-api
  slug: open-faa-safety-assurance-system-api
common:
- group: commercial
  href: https://artifacts.apis.io/faa/finops/faa-finops.yml
  title: ''
  type: FinOps
  url: finops/faa-finops.yml
- group: design
  href: https://artifacts.apis.io/faa/rules/faa-rules.yml
  title: ''
  type: Spectral
  url: rules/faa-rules.yml
- group: design
  href: https://artifacts.apis.io/faa/json-ld/faa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/faa-context.jsonld
- group: design
  href: https://artifacts.apis.io/faa/vocabulary/faa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/faa-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/faa/changelog/faa-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/faa-changelog.yml
- group: other
  href: https://artifacts.apis.io/faa/hosts/faa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faa-hosts.yml
- group: other
  href: https://artifacts.apis.io/faa/vendors/faa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/faa-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.faa.gov/newsroom
- group: commercial
  title: ''
  type: Pricing
  url: https://apim-api.apic4e.faa.gov/portal/environments/DEFAULT/apis/{id}/plans
- group: other
  href: https://artifacts.apis.io/faa/capabilities/faa-capability-edges.yml
  title: Federal Aviation Administration Business Capability Map
  type: CapabilityMap
  url: capabilities/faa-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/faa/overlays/faa-aeronautic-product-release-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/faa-aeronautic-product-release-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/faa/skills/faa-track-nasr-28-day-cycle.md
  title: ''
  type: AgentSkill
  url: skills/faa-track-nasr-28-day-cycle.md
- group: agent
  href: https://artifacts.apis.io/faa/skills/faa-fetch-terminal-procedures-and-charts.md
  title: ''
  type: AgentSkill
  url: skills/faa-fetch-terminal-procedures-and-charts.md
- group: other
  href: https://artifacts.apis.io/faa/overlays/faa-air-carrier-prd-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/faa-air-carrier-prd-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/faa/overlays/faa-safety-assurance-system-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/faa-safety-assurance-system-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/faa/agentic-access/faa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/faa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/faa/security/faa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/faa/authentication/faa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/faa-authentication.yml
- group: auth
  href: https://artifacts.apis.io/faa/security/faa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/faa-vulnerability-disclosure.yml
- group: auth
  title: FAA Vulnerability Disclosure Policy
  type: Security
  url: https://www.faa.gov/web_policies/vulnerability_disclosure_policy
- group: design
  href: https://artifacts.apis.io/faa/conventions/faa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/faa-conventions.yml
- group: design
  href: https://artifacts.apis.io/faa/errors/faa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/faa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/faa/lifecycle/faa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/faa-lifecycle.yml
- group: operate
  title: FAA NMS system metrics — the only published operational dashboard for an FAA API
  type: StatusPage
  url: https://nms.aim.faa.gov/#system-metrics
- group: operate
  title: NOTAM modernization — USNS and FNS retirement and transition schedule
  type: Deprecation
  url: https://nms.aim.faa.gov/
- group: design
  href: https://artifacts.apis.io/faa/conformance/faa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/faa-conformance.yml
- group: design
  href: https://artifacts.apis.io/faa/data-model/faa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/faa-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/faa/plans/faa-plans.yml
  title: ''
  type: Plans
  url: plans/faa-plans.yml
- group: operate
  href: https://artifacts.apis.io/faa/rate-limits/faa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/faa-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/faa/packages/faa-packages.yml
  title: ''
  type: Packages
  url: packages/faa-packages.yml
- group: build
  href: https://artifacts.apis.io/faa/packages/faa-packages.yml
  title: FAA SWIM first-party Java clients (fns-client, jms-client, aixm-5.1, swim-utilities)
  type: SDKs
  url: packages/faa-packages.yml
- group: agent
  href: https://artifacts.apis.io/faa/well-known/faa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/faa-well-known.yml
- group: other
  title: FAA Gravitee developer-portal catalog API (unauthenticated, machine-readable)
  type: APICatalog
  url: https://apim-api.apic4e.faa.gov/portal/environments/DEFAULT/apis
- group: agent
  href: https://artifacts.apis.io/faa/mcp/faa-mcp.yml
  title: Candidate MCP tool manifest derived from the FAA CC0 OpenAPIs — not published by the FAA
  type: X-MCPServerCandidate
  url: mcp/faa-mcp.yml
- group: agent
  href: https://artifacts.apis.io/faa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/faa/asyncapi/faa-swim-event-surface.yml
  title: FAA SWIM event surface (Solace JMS; no AsyncAPI published)
  type: Events
  url: asyncapi/faa-swim-event-surface.yml
- group: docs
  title: FAA developer portal API reference (Gravitee Swagger pages)
  type: APIReference
  url: https://api.faa.gov/
- group: start
  title: FAA Data Portal — "Get started by creating an API key"
  type: GettingStarted
  url: https://www.faa.gov/data
- group: start
  title: ''
  type: SignUp
  url: https://portal.apic4e.faa.gov/
- group: operate
  title: ''
  type: Support
  url: https://www.faa.gov/contact
- group: company
  title: Cleared for Takeoff
  type: Blog
  url: https://www.faa.gov/blog/cleared_for_takeoff
- group: build
  title: FAA SWIM
  type: GitHubOrganization
  url: https://github.com/faa-swim
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.faa.gov/privacy/
- group: commercial
  title: FAA Web Policies and Notices
  type: TermsOfService
  url: https://www.faa.gov/web_policies
- group: commercial
  title: Creative Commons Zero (CC0) — declared in the ASWS and APRA OpenAPI
  type: License
  url: https://creativecommons.org/publicdomain/zero/1.0/legalcode
- group: company
  title: ''
  type: Website
  url: https://www.faa.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://api.faa.gov/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.faa.gov/
- group: start
  title: ''
  type: DataPortal
  url: https://www.faa.gov/data
- group: other
  title: ''
  type: DataCatalog
  url: https://catalog.data.faa.gov/dataset
- group: other
  title: ''
  type: OpenData
  url: https://ais-faa.opendata.arcgis.com/
- group: other
  title: ''
  type: OpenData
  url: https://udds-faa.opendata.arcgis.com/
- group: other
  title: ''
  type: BulkDownload
  url: https://registry.faa.gov/database/ReleasableAircraft.zip
- group: company
  title: ''
  type: Website
  url: https://registry.faa.gov/aircraftinquiry/
- group: company
  title: ''
  type: Website
  url: https://www.faa.gov/air_traffic/technology/swim
- group: company
  title: ''
  type: Website
  url: https://portal.swim.faa.gov/
- group: company
  title: ''
  type: Website
  url: https://drs.faa.gov/browse
- group: company
  title: ''
  type: Website
  url: https://adip.faa.gov/agis/public/
- group: company
  title: ''
  type: Website
  url: https://www.faa.gov/uas/programs_partnerships/data_exchange
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/faa
- group: other
  href: https://artifacts.apis.io/faa/privacy/faa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/faa-privacy-policy.yml
created: '2026-07-28'
description: The Federal Aviation Administration (FAA) is the United States civil aviation authority, an operating administration of the U.S. Department of Transportation. It regulates and certificates aircraft, airmen, airports and air carriers, operates the National Airspace System and its air traffic control, and issues the aeronautical information the entire U.S. travel and aviation chain runs on — NOTAMs, TFRs, charts, the 28-day NASR subscription, aircraft registration and airport data. It sits upstream of commercial travel distribution rather than inside it — the FAA sells no inventory and is not a GDS, NDC or channel participant, but every airline, GDS, OTA, flight-planning app and drone service supplier in the United States consumes FAA data as a source of truth. Its API posture is genuinely mixed and honest reporting requires saying so. The Airport Status Web Service and the Aeronautic Product Release API are published under a Creative Commons Zero licence, answer unauthenticated
  over HTTPS, and ship real OpenAPI 3.0.1 documents through a public Gravitee developer portal at api.faa.gov. Alongside them the FAA runs a CKAN 2.11.4 catalog and two ArcGIS Open Data hubs with DCAT-US 1.1 feeds and bulk CSV/GeoJSON/KML export. But the NOTAM API, the Air Carrier Pilot Records Database API and SWIM are gated — client_id/client_secret headers, operator eligibility restricted by regulation, or an executed SWIM agreement — and LAANC drone authorization is reachable only through FAA-approved UAS Service Suppliers, never directly.
finops:
- has_sources: true
  method: derived
  name: Federal Aviation Administration Finops
  primary_unit: ''
  service_category: ''
  slug: faa-finops
  template: true
image: https://www.faa.gov/themes/custom/faa/favicon.png
json_schemas:
- name: AirportEvent
  property_count: 12
  slug: faa-airport-event
- name: AIRPORT_STATUS_INFORMATION
  property_count: 3
  slug: faa-airport-status-information
- name: AirportStatus
  property_count: 10
  slug: faa-airport-status
- name: ArtccBoundary
  property_count: 2
  slug: faa-artcc-boundary
- name: Delays
  property_count: 4
  slug: faa-delays
- name: OperationsPlan
  property_count: 3
  slug: faa-operations-plan
- name: pilotData_example
  property_count: 0
  slug: faa-pilot-data-example
- name: pilotDataSearch_example
  property_count: 0
  slug: faa-pilot-data-search-example
- name: pilotDataSearchResponse_example
  property_count: 0
  slug: faa-pilot-data-search-response-example
- name: trackingData_example
  property_count: 0
  slug: faa-tracking-data-example
jsonld:
- class_count: 31
  name: Faa Context
  property_count: 104
  slug: faa-context
layout: provider
modified: '2026-07-28'
name: Federal Aviation Administration
nav: Providers
network: true
overview: 'Federal Aviation Administration publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Air Carrier API, Axhsubmitdiscrepancies API, Coded Instrument Flight Procedures (CIFP) API, and 38 more. Tagged areas include Travel, United States, Aviation, Airports, and Government.


  The Federal Aviation Administration catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Federal Aviation Administration''s developer surface includes changelog, pricing, authentication, API reference, getting-started guide, signup flow, support, and 54 more developer resources.'
plans:
- name: Federal Aviation Administration Plans
  plan_count: 5
  slug: faa-plans
random_paper: 16
rate_limits:
- limit_count: 1
  name: Federal Aviation Administration Rate Limits
  slug: faa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Federal Aviation Administration API Rules
  rule_count: 51
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 12
  slug: faa-rules
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.3
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.17
  coverage:
    artifact_dirs: 41
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 62.8
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 96.0
      derived: 0
      marker_coverage: 24.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/faa/faa-2026-08-07T165207.png
security:
- kind: authentication
  name: Federal Aviation Administration Authentication
  slug: faa-authentication
  summary_line: none/apiKey · 5 schemes
- kind: domain-security
  name: Federal Aviation Administration Domain Security
  slug: faa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Federal Aviation Administration Vulnerability Disclosure
  slug: faa-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: check-us-airport-delays-and-ground-stops
  slug: faa-check-airport-delays
  url: https://artifacts.apis.io/faa/skills/faa-check-airport-delays.md
- name: fetch-faa-terminal-procedures-and-vfr-ifr-charts
  slug: faa-fetch-terminal-procedures-and-charts
  url: https://artifacts.apis.io/faa/skills/faa-fetch-terminal-procedures-and-charts.md
- name: track-and-download-the-nasr-28-day-subscription
  slug: faa-track-nasr-28-day-cycle
  url: https://artifacts.apis.io/faa/skills/faa-track-nasr-28-day-cycle.md
slug: faa
tags:
- Travel
- United States
- Aviation
- Airports
- Government
- Regulator
- Open Data
- Airspace
- Drones
- Aeronautical Information
website: https://www.faa.gov/
---
