---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: U.S. Department of Transportation Agentic Access
  operation_count: 97
  slug: us-dot-agentic-access
  summary_line: 97 operations · 15 acting
api_count: 12
apis:
- description: The Federal Aviation Administration's open data catalog, running CKAN 2.11.4 and exposing the full CKAN Action API v3 anonymously at /api/3/action/. package_list, package_search, package_show, organiz
  name: FAA Data Catalog (CKAN Action API v3)
  slug: faa-data-catalog-ckan-api
- description: 'The departmental open data platform, served from both data.transportation.gov and datahub.transportation.gov on Socrata SODA 2.1. For travel and aviation this is where the DOT Office of the Assistant '
  name: DOT Data Hub Open Data API
  slug: dot-data-hub-soda-api
- description: The Bureau of Transportation Statistics open data platform on Socrata SODA 2.1, and the authoritative record of US commercial aviation activity. Aviation holdings verified live include T-100 segment s
  name: Bureau of Transportation Statistics Open Data API
  slug: bts-open-data-soda-api
- description: The National Highway Traffic Safety Administration's Vehicle Product Information Catalog and VIN decoder, and the most widely consumed API in the department. Decodes any US-market VIN into make, model
  name: NHTSA vPIC (Vehicle Product Information Catalog) API
  slug: nhtsa-vpic-api
- description: 'The NHTSA public safety API that powers the dynamic search applications on nhtsa.gov. Three families: /recalls for safety recalls by vehicle or campaign number, /complaints for consumer complaints fil'
  name: NHTSA Safety API (recalls, complaints, safety ratings)
  slug: nhtsa-safety-api
- description: The Federal Railroad Administration's rail safety web services, and the only SOAP surface in the department. Two WSDL 1.1 contracts were retrieved live and harvested verbatim on 2026-07-28. The Master
  name: FRA Safety Data Web Services
  slug: fra-safety-data-api
- description: The Federal Motor Carrier Safety Administration's carrier data API — real-time queries on motor carrier registration, authority and safety data, including all of the passenger carrier data that used t
  name: FMCSA QCMobile API
  slug: fmcsa-qcmobile-api
- baseURL: https://external.apic4e.faa.gov
  baseurl_source: contract
  description: The AirCarrierApi API from U.S. Department of Transportation — 4 operation(s) for aircarrierapi.
  name: U.S. Department of Transportation Air Carrier API
  slug: us-dot-aircarrierapi-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  description: The Axhsubmitdiscrepancies API from U.S. Department of Transportation — 1 operation(s) for axhsubmitdiscrepancies.
  name: U.S. Department of Transportation Axhsubmitdiscrepancies API
  slug: us-dot-axhsubmitdiscrepancies-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The Coded Instrument Flight Procedures (CIFP) API from U.S. Department of Transportation — 2 operation(s) for coded instrument flight procedures (cifp).
  name: U.S. Department of Transportation Coded Instrument Flight Procedures (CIFP) API
  slug: us-dot-coded-instrument-flight-procedures-cifp-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The Daily Digital Obstacle File (DDOF) API from U.S. Department of Transportation — 2 operation(s) for daily digital obstacle file (ddof).
  name: U.S. Department of Transportation Daily Digital Obstacle File (DDOF) API
  slug: us-dot-daily-digital-obstacle-file-ddof-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The Digital Enroute Charts US (DDECUS) API from U.S. Department of Transportation — 2 operation(s) for digital enroute charts us (ddecus).
  name: U.S. Department of Transportation Digital Enroute Charts US (DDECUS) API
  slug: us-dot-digital-enroute-charts-us-ddecus-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  description: The Digital Enroute Supplement (DERS) API from U.S. Department of Transportation — 2 operation(s) for digital enroute supplement (ders).
  name: U.S. Department of Transportation Digital Enroute Supplement (DERS) API
  slug: us-dot-digital-enroute-supplement-ders-api
- baseURL: https://external.apic4e.faa.gov
  baseurl_source: contract
  description: The FAA Airport Status Service API from U.S. Department of Transportation — 2 operation(s) for faa airport status service.
  name: U.S. Department of Transportation FAA Airport Status Service API
  slug: us-dot-faa-airport-status-service-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The Grand Canyon VFR Chart API from U.S. Department of Transportation — 2 operation(s) for grand canyon vfr chart.
  name: U.S. Department of Transportation Grand Canyon VFR Chart API
  slug: us-dot-grand-canyon-vfr-chart-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The Gulf of Mexico IFR Enroute Chart API from U.S. Department of Transportation — 2 operation(s) for gulf of mexico ifr enroute chart.
  name: U.S. Department of Transportation Gulf of Mexico IFR Enroute Chart API
  slug: us-dot-gulf-of-mexico-ifr-enroute-chart-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The IFR Enroute Charts API from U.S. Department of Transportation — 2 operation(s) for ifr enroute charts.
  name: U.S. Department of Transportation IFR Enroute Charts API
  slug: us-dot-ifr-enroute-charts-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The IFR Planning Charts API from U.S. Department of Transportation — 2 operation(s) for ifr planning charts.
  name: U.S. Department of Transportation IFR Planning Charts API
  slug: us-dot-ifr-planning-charts-api
- baseURL: https://yourhostname
  baseurl_source: contract
  description: The log file API from U.S. Department of Transportation — 1 operation(s) for log file.
  name: U.S. Department of Transportation log file API
  slug: us-dot-log-file-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  conformant_ops: 0
  description: The NASR 28 Day Subscription API from U.S. Department of Transportation — 2 operation(s) for nasr 28 day subscription.
  name: U.S. Department of Transportation NASR 28 Day Subscription API
  slug: us-dot-nasr-28-day-subscription-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  description: The Oceanic Route Charts API from U.S. Department of Transportation — 2 operation(s) for oceanic route charts.
  name: U.S. Department of Transportation Oceanic Route Charts API
  slug: us-dot-oceanic-route-charts-api
- baseURL: https://yourhostname
  baseurl_source: contract
  description: The PDM API from U.S. Department of Transportation — 1 operation(s) for pdm.
  name: U.S. Department of Transportation PDM API
  slug: us-dot-pdm-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  description: The Sectional Charts API from U.S. Department of Transportation — 2 operation(s) for sectional charts.
  name: U.S. Department of Transportation Sectional Charts API
  slug: us-dot-sectional-charts-api
- baseURL: https://yourhostname
  baseurl_source: contract
  description: The SNMP API from U.S. Department of Transportation — 1 operation(s) for snmp.
  name: U.S. Department of Transportation SNMP API
  slug: us-dot-snmp-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  description: The Supplement Chart API from U.S. Department of Transportation — 2 operation(s) for supplement chart .
  name: U.S. Department of Transportation Supplement Chart API
  slug: us-dot-supplement-chart-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  description: The Terminal Area Charts API from U.S. Department of Transportation — 2 operation(s) for terminal area charts.
  name: U.S. Department of Transportation Terminal Area Charts API
  slug: us-dot-terminal-area-charts-api
- baseURL: https://yourhostname
  baseurl_source: contract
  description: The TIM API from U.S. Department of Transportation — 2 operation(s) for tim.
  name: U.S. Department of Transportation TIM API
  slug: us-dot-tim-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  description: The US Terminal Procedures Publication (TPP) API from U.S. Department of Transportation — 2 operation(s) for us terminal procedures publication (tpp).
  name: U.S. Department of Transportation US Terminal Procedures Publication (TPP) API
  slug: us-dot-us-terminal-procedures-publication-tpp-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  description: The US VFR Wall Planning Chart API from U.S. Department of Transportation — 2 operation(s) for us vfr wall planning chart.
  name: U.S. Department of Transportation US VFR Wall Planning Chart API
  slug: us-dot-us-vfr-wall-planning-chart-api
- baseURL: https://yourhostname
  baseurl_source: contract
  description: The Version API from U.S. Department of Transportation — 1 operation(s) for version.
  name: U.S. Department of Transportation Version API
  slug: us-dot-version-api
- baseURL: https://external-api.faa.gov/apra
  baseurl_source: declared
  description: The VFR Helicopter Route Chart API from U.S. Department of Transportation — 4 operation(s) for vfr helicopter route chart.
  name: U.S. Department of Transportation VFR Helicopter Route Chart API
  slug: us-dot-vfr-helicopter-route-chart-api
- description: 'The FMCSA SaferBus API is a RESTful service making available safety performance data for U.S. DOT-registered bus companies. It enables developers to build consumer-facing products that help travelers '
  name: FMCSA SaferBus API
  slug: fmcsa-saferbus-api
- description: NHTSA provides public datasets and APIs covering vehicle safety complaints, recalls, safety ratings (NCAP), and defect investigations. Complaint data entered into NHTSA's Office of Defects Investigati
  name: NHTSA Datasets and APIs
  slug: nhtsa-datasets-api
- description: 'The U.S. Department of Transportation Open Data Portal provides access to transportation datasets published by DOT agencies including FMCSA, NHTSA, FTA, BTS, FAA, PHMSA, and more. The portal supports '
  name: DOT Open Data Portal
  slug: dot-data-portal
- baseURL: https://catalog.data.faa.gov/api/3
  baseurl_source: declared
  description: Child Seat search and list endpoints
  name: U.S. Department of Transportation Child Seats API
  slug: us-dot-childseats-api
- baseURL: https://catalog.data.faa.gov/api/3
  baseurl_source: declared
  description: Equipment search and list endpoints
  name: U.S. Department of Transportation Equipment API
  slug: us-dot-equipment-api
- baseURL: https://catalog.data.faa.gov/api/3
  baseurl_source: declared
  description: Early Warning Report endpoints
  name: U.S. Department of Transportation Ewr API
  slug: us-dot-ewr-api
- baseURL: https://catalog.data.faa.gov/api/3
  baseurl_source: declared
  description: Foreign Campaign search and list endpoints
  name: U.S. Department of Transportation Foreign Campaigns API
  slug: us-dot-foreigncampaigns-api
- baseURL: https://catalog.data.faa.gov/api/3
  baseurl_source: declared
  description: Recalls, Investigations, Complaints, and Manufacturer Communications
  name: U.S. Department of Transportation Safety Issues API
  slug: us-dot-safetyissues-api
- baseURL: https://catalog.data.faa.gov/api/3
  baseurl_source: declared
  description: Tire search and list endpoints
  name: U.S. Department of Transportation Tires API
  slug: us-dot-tires-api
- baseURL: https://catalog.data.faa.gov/api/3
  baseurl_source: declared
  description: Vehicle search and list endpoints
  name: U.S. Department of Transportation Vehicles API
  slug: us-dot-vehicles-api
artifact_total: 66
asyncapis:
- description: ''
  name: Us Dot Event Surfaces
  slug: us-dot-event-surfaces
- description: DERIVED, NOT PUBLISHED BY USDOT. The U.S. Department of Transportation publishes no AsyncAPI document. This document is a faithful derivation of the Kafka topic catalog the USDOT ITS Joint Program Off
  name: USDOT ITS JPO Operational Data Environment (ODE) — Kafka event surface
  slug: us-dot-its-jpo-ode-asyncapi
collections:
- collection_type: open
  name: Aeronautic Product Release API
  slug: open-us-dot-faa-aeronautic-product-release-api
- collection_type: open
  name: PRD Air Carrier API
  slug: open-us-dot-faa-air-carrier-prd-api
- collection_type: open
  name: Airport Status Web Service
  slug: open-us-dot-faa-airport-status-web-service
- collection_type: open
  name: sas-api
  slug: open-us-dot-faa-safety-assurance-system-api
- collection_type: open
  name: ODE REST API
  slug: open-us-dot-its-jpo-ode-rest-api
common:
- group: other
  href: https://artifacts.apis.io/us-dot/capabilities/us-dot-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/us-dot-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/usdot-jpo-ode/jpo-ode/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/usdot-jpo-ode/jpo-ode/releases
- group: other
  href: https://artifacts.apis.io/us-dot/overlays/us-dot-faa-aeronautic-product-release-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/us-dot-faa-aeronautic-product-release-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/us-dot/skills/us-dot-download-aeronautical-products.md
  title: ''
  type: AgentSkill
  url: skills/us-dot-download-aeronautical-products.md
- group: other
  href: https://artifacts.apis.io/us-dot/overlays/us-dot-faa-air-carrier-prd-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/us-dot-faa-air-carrier-prd-overlay.yaml
- group: other
  href: https://artifacts.apis.io/us-dot/overlays/us-dot-faa-safety-assurance-system-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/us-dot-faa-safety-assurance-system-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/us-dot/skills/us-dot-submit-sas-discrepancy.md
  title: ''
  type: AgentSkill
  url: skills/us-dot-submit-sas-discrepancy.md
- group: other
  href: https://artifacts.apis.io/us-dot/overlays/us-dot-its-jpo-ode-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/us-dot-its-jpo-ode-rest-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/us-dot/skills/us-dot-deposit-tim-to-roadside-unit.md
  title: ''
  type: AgentSkill
  url: skills/us-dot-deposit-tim-to-roadside-unit.md
- group: agent
  href: https://artifacts.apis.io/us-dot/mcp/us-dot-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/us-dot-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.transportation.gov/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.transportation.gov/developer
- group: start
  title: ''
  type: Portal
  url: https://api.faa.gov/s/
- group: start
  title: ''
  type: Portal
  url: https://data.transportation.gov/
- group: start
  title: ''
  type: Portal
  url: https://data.bts.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://api.faa.gov/s/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.socrata.com/docs/queries/
- group: start
  title: ''
  type: GettingStarted
  url: https://mobile.fmcsa.dot.gov/QCDevsite/docs/getStarted
- group: operate
  title: ''
  type: Support
  url: https://api.faa.gov/s/help
- group: company
  title: ''
  type: Blog
  url: https://www.transportation.gov/blog
- group: start
  title: ''
  type: SignUp
  url: https://mobile.fmcsa.dot.gov/QCDevsite/logingovInfo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.transportation.gov/web-policies
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.transportation.gov/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.transportation.gov/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/us-dot/security/us-dot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/us-dot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/us-dot/security/us-dot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-dot-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/us-dot/authentication/us-dot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/us-dot-authentication.yml
- group: design
  href: https://artifacts.apis.io/us-dot/conventions/us-dot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/us-dot-conventions.yml
- group: design
  href: https://artifacts.apis.io/us-dot/errors/us-dot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/us-dot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/us-dot/lifecycle/us-dot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/us-dot-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.socrata.com/
- group: operate
  href: https://artifacts.apis.io/us-dot/changelog/us-dot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/us-dot-changelog.yml
- group: design
  href: https://artifacts.apis.io/us-dot/conformance/us-dot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/us-dot-conformance.yml
- group: design
  href: https://artifacts.apis.io/us-dot/data-model/us-dot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/us-dot-data-model.yml
- group: build
  href: https://artifacts.apis.io/us-dot/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: build
  href: https://artifacts.apis.io/us-dot/packages/us-dot-packages.yml
  title: ''
  type: Packages
  url: packages/us-dot-packages.yml
- group: agent
  href: https://artifacts.apis.io/us-dot/well-known/us-dot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/us-dot-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://data.transportation.gov/data.json
- group: agent
  href: https://artifacts.apis.io/us-dot/llms/us-dot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/us-dot-llms.txt
- group: agent
  href: https://artifacts.apis.io/us-dot/agentic-access/us-dot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/us-dot-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/us-dot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/us-dot/mcp/us-dot-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/us-dot-tool-crosswalk.yml
- group: docs
  href: https://artifacts.apis.io/us-dot/asyncapi/us-dot-its-jpo-ode-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/us-dot-its-jpo-ode-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/us-dot/json-schema/us-dot-wzdx-4.2-workzonefeed.json
  title: ''
  type: JSONSchema
  url: json-schema/us-dot-wzdx-4.2-workzonefeed.json
- group: docs
  href: https://artifacts.apis.io/us-dot/json-schema/us-dot-wzdx-4.2-devicefeed.json
  title: ''
  type: JSONSchema
  url: json-schema/us-dot-wzdx-4.2-devicefeed.json
- group: docs
  href: https://artifacts.apis.io/us-dot/json-schema/us-dot-wzdx-4.2-roadeventfeature.json
  title: ''
  type: JSONSchema
  url: json-schema/us-dot-wzdx-4.2-roadeventfeature.json
- group: docs
  href: https://artifacts.apis.io/us-dot/json-schema/us-dot-wzdx-4.2-feedinfo.json
  title: ''
  type: JSONSchema
  url: json-schema/us-dot-wzdx-4.2-feedinfo.json
- group: docs
  href: https://artifacts.apis.io/us-dot/json-schema/us-dot-wzdx-4.2-boundingbox.json
  title: ''
  type: JSONSchema
  url: json-schema/us-dot-wzdx-4.2-boundingbox.json
- group: docs
  href: https://artifacts.apis.io/us-dot/json-schema/us-dot-wzdx-4.2-direction.json
  title: ''
  type: JSONSchema
  url: json-schema/us-dot-wzdx-4.2-direction.json
- group: other
  title: ''
  type: BulkData
  url: https://www.transtats.bts.gov/
- group: other
  title: ''
  type: BulkData
  url: https://registry.faa.gov/database/ReleasableAircraft.zip
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usdot-jpo-ode
- group: other
  title: ''
  type: X
  url: https://x.com/USDOT
- group: commercial
  title: ''
  type: License
  url: https://www.usa.gov/government-works
- group: other
  title: ''
  type: Regulation
  url: https://www.ecfr.gov/current/title-14/chapter-II/subchapter-A/part-256
- group: commercial
  href: https://artifacts.apis.io/us-dot/terms/us-dot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/us-dot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/us-dot/eligibility/us-dot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/us-dot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/us-dot/ai-preferences/us-dot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/us-dot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/us-dot/data-license/us-dot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/us-dot-data-license.yml
created: '2026-07-28'
description: 'The U.S. Department of Transportation (DOT) is the federal transportation regulator for the United States, the deepest travel market in the world. In aviation DOT is not a participant in the distribution chain — it is the counterweight to it: through the Office of the Secretary it writes and enforces 14 CFR Part 256 on electronic airline information systems (explicitly naming global distribution systems, corporate booking tools and internet flight search tools), Part 257 on code-share disclosure, Part 250 on oversales, Part 259 on enhanced passenger protections, Part 260 on fare and ancillary fee refunds, and 399.84 on full-fare advertising. Its Bureau of Transportation Statistics is the sole authoritative source for US airline economics — T-100 segment traffic, Form 41 financials, the Consumer Airfare Report city-pair fare tables, denied boardings and mishandled baggage — published as free Socrata SODA APIs. Its Federal Aviation Administration operates a Gravitee API portal
  at api.faa.gov whose public catalog is enumerable without login and serves genuinely open, unauthenticated OpenAPI 3.0.1 services for national airspace delay status and aeronautical chart product releases, alongside gated APIs for pilot records and safety reporting. Beyond aviation the operating administrations each run their own surface: NHTSA publishes anonymous vehicle, recall, complaint and safety-rating APIs; FRA publishes SOAP/WSDL rail safety services; FMCSA issues the department''s only self-serve API key behind a Login.gov account. API posture, honestly: transportation.gov itself is bot-blocked (HTTP 403 to any non-browser client) and publishes no departmental OpenAPI, there is no OAuth, no idempotency key, no RFC 9457 errors, no Sunset headers and no security.txt anywhere — but the data surfaces underneath are open, unmetered, public domain and fully bulk-exportable. This is a provider with an excellent exit path and no commercial lock-in of any kind.'
examples:
- key_count: 6
  name: U.S. Department of Transportation Faa Sas Submit Discrepancies Request
  slug: us-dot-faa-sas-submit-discrepancies-request
- key_count: 4
  name: U.S. Department of Transportation Faa Sas Submit Discrepancies Response
  slug: us-dot-faa-sas-submit-discrepancies-response
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dot.png
json_schemas:
- name: GeoJSON Bounding Box
  property_count: 0
  slug: us-dot-wzdx-4.2-boundingbox
- name: WZDx v4.2 DeviceFeed
  property_count: 4
  slug: us-dot-wzdx-4.2-devicefeed
- name: Direction Enumerated Type
  property_count: 0
  slug: us-dot-wzdx-4.2-direction
- name: WZDx Feed Information
  property_count: 8
  slug: us-dot-wzdx-4.2-feedinfo
- name: Road Event Feature (GeoJSON Feature)
  property_count: 5
  slug: us-dot-wzdx-4.2-roadeventfeature
- name: WZDx v4.2 Work Zone Feed
  property_count: 5
  slug: us-dot-wzdx-4.2-workzonefeed
layout: provider
modified: '2026-07-28'
name: U.S. Department of Transportation
nav: Providers
network: true
overview: 'U.S. Department of Transportation publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Air Carrier API, Axhsubmitdiscrepancies API, Coded Instrument Flight Procedures (CIFP) API, and 38 more. Tagged areas include Travel, United States, Aviation, Airlines, and Airports.


  The U.S. Department of Transportation catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  U.S. Department of Transportation''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 53 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: U.S. Department of Transportation API Rules
  rule_count: 58
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 19
  slug: us-dot-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.56
      facet: regulatory
      mean: 13.3
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.47
  coverage:
    artifact_dirs: 38
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 57.9
    developer_ergonomics: 58.9
    discoverability: 89.3
    operational_transparency: 42.9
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
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 80.6
      derived: 0
      marker_coverage: 0.0
      total: 31
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 30.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/us-dot/us-dot-2026-08-17T082655.png
security:
- kind: authentication
  name: U.S. Department of Transportation Authentication
  slug: us-dot-authentication
  summary_line: none/apiKey · 8 schemes
- kind: domain-security
  name: U.S. Department of Transportation Domain Security
  slug: us-dot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: U.S. Department of Transportation Vulnerability Disclosure
  slug: us-dot-vulnerability-disclosure
  summary_line: Bugcrowd
skill_count: 5
skills:
- name: Check US airport delays and ground stops
  slug: us-dot-check-airport-delays
- name: Deposit a Traveler Information Message to a roadside unit (ODE)
  slug: us-dot-deposit-tim-to-roadside-unit
- name: Download FAA aeronautical charts and airspace data
  slug: us-dot-download-aeronautical-products
- name: Query BTS and DOT open data with SoQL
  slug: us-dot-query-bts-aviation-statistics
- name: Submit a passenger hazmat discrepancy to the FAA SAS
  slug: us-dot-submit-sas-discrepancy
slug: us-dot
tags:
- Travel
- United States
- Aviation
- Airlines
- Airports
- Government
- Regulator
- Aviation Consumer Protection
- Open Data
- Transportation
- Safety
- Statistics
- Automotive
- Rail
- Real-Time
website: https://www.transportation.gov/
---
