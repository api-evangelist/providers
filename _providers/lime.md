---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Lime Agentic Access
  operation_count: 6
  slug: lime-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL_template: https://data.lime.bike/api/partners/v2/gbfs/{city}
  baseurl_source: spec_template
  conformant_ops: 1
  description: The Free Bike Status API from Lime — 1 operation(s) for free bike status.
  name: Lime Free Bike Status API
  phrasing_intents:
  - id: getFreeBikeStatus
    intent: Get real-time status of free-floating bikes
    question: Where are the free-floating Lime bikes and scooters right now?
  phrasing_ops: 1
  slug: lime-free-bike-status-api
- baseURL_template: https://data.lime.bike/api/partners/v2/gbfs/{city}
  baseurl_source: spec_template
  conformant_ops: 1
  description: The Gbfs.json API from Lime — 1 operation(s) for gbfs.json.
  name: Lime Gbfs.json API
  phrasing_intents:
  - id: getGbfsDiscovery
    intent: Get the city system's GBFS discovery document
    question: Where are all the GBFS sub-feeds for a city system?
  phrasing_ops: 1
  slug: lime-gbfs-json-api
- baseURL_template: https://data.lime.bike/api/partners/v2/gbfs/{city}
  baseurl_source: spec_template
  conformant_ops: 1
  description: The Station Information API from Lime — 1 operation(s) for station information.
  name: Lime Station Information API
  phrasing_intents:
  - id: getStationInformation
    intent: Get static station information
    question: What are the static details of Lime stations in a city?
  phrasing_ops: 1
  slug: lime-station-information-api
- baseURL_template: https://data.lime.bike/api/partners/v2/gbfs/{city}
  baseurl_source: spec_template
  conformant_ops: 0
  description: The Station Status API from Lime — 1 operation(s) for station status.
  name: Lime Station Status API
  phrasing_intents:
  - id: getStationStatus
    intent: Get station availability
    question: How many scooters and docks are available at each station?
  phrasing_ops: 1
  slug: lime-station-status-api
- baseURL_template: https://data.lime.bike/api/partners/v2/gbfs/{city}
  baseurl_source: spec_template
  conformant_ops: 1
  description: The System Information API from Lime — 1 operation(s) for system information.
  name: Lime System Information API
  phrasing_intents:
  - id: getSystemInformation
    intent: Get system metadata
    question: What is the name of the Lime system and its timezone?
  phrasing_ops: 1
  slug: lime-system-information-api
- baseURL_template: https://data.lime.bike/api/partners/v2/gbfs/{city}
  baseurl_source: spec_template
  conformant_ops: 1
  description: The Vehicle Types API from Lime — 1 operation(s) for vehicle types.
  name: Lime Vehicle Types API
  phrasing_intents:
  - id: getVehicleTypes
    intent: List vehicle types in the system
    question: What kinds of scooters and bikes are available in the system?
  phrasing_ops: 1
  slug: lime-vehicle-types-api
artifact_total: 24
collections:
- collection_type: open
  name: Lime GBFS Public Feed Free Bike Status API
  slug: open-lime-free-bike-status-api
- collection_type: open
  name: Lime GBFS Public Feed Free Bike Status Gbfs.json API
  slug: open-lime-gbfs-json-api
- collection_type: open
  name: Lime GBFS Public Feed
  slug: open-lime-gbfs
- collection_type: open
  name: Lime GBFS Public Feed Free Bike Status Station Information API
  slug: open-lime-station-information-api
- collection_type: open
  name: Lime GBFS Public Feed Free Bike Status Station Status API
  slug: open-lime-station-status-api
- collection_type: open
  name: Lime GBFS Public Feed Free Bike Status System Information API
  slug: open-lime-system-information-api
- collection_type: open
  name: Lime GBFS Public Feed Free Bike Status Vehicle Types API
  slug: open-lime-vehicle-types-api
common:
- group: design
  href: https://artifacts.apis.io/lime/rules/lime-rules.yml
  title: ''
  type: Spectral
  url: rules/lime-rules.yml
- group: design
  href: https://artifacts.apis.io/lime/json-ld/lime-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lime-context.jsonld
- group: design
  href: https://artifacts.apis.io/lime/vocabulary/lime-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lime-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lime/data-model/lime-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lime-data-model.yml
- group: auth
  href: https://artifacts.apis.io/lime/security/lime-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lime-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/lime/conformance/lime-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lime-conformance.yml
- group: other
  href: https://artifacts.apis.io/lime/overlays/lime-free-bike-status-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lime-free-bike-status-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/lime/well-known/lime-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lime-security.txt
- group: agent
  href: https://artifacts.apis.io/lime/well-known/lime-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lime-well-known.yml
- group: other
  href: https://artifacts.apis.io/lime/hosts/lime-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lime-hosts.yml
- group: build
  href: https://artifacts.apis.io/lime/integrations/lime-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lime-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lime/vendors/lime-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lime-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.li.me/blog
- group: other
  href: https://artifacts.apis.io/lime/capabilities/lime-capability-edges.yml
  title: Lime Business Capability Map
  type: CapabilityMap
  url: capabilities/lime-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lime/agentic-access/lime-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lime-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lime/security/lime-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lime-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lime/security/lime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lime-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.li.me
- group: company
  title: ''
  type: About
  url: https://www.li.me/about
- group: company
  title: ''
  type: Newsroom
  url: https://www.li.me/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.li.me/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.li.me/contact-us
- group: operate
  title: ''
  type: Support
  url: https://help.li.me
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.li.me/legal/user-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.li.me/legal/privacy-policy
- group: commercial
  title: ''
  type: GBFSTerms
  url: https://www.li.me/legal/public-gbfs-terms
- group: other
  title: ''
  type: Sustainability
  url: https://www.li.me/sustainability
- group: other
  title: ''
  type: Safety
  url: https://www.li.me/safety
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/limebike
- group: other
  title: ''
  type: DataSharing
  url: https://github.com/limebike/data-sharing
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/limebike
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/limebike
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/li.me
- group: other
  href: https://artifacts.apis.io/lime/privacy/lime-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lime-privacy-policy.yml
created: '2026-05-25'
description: Lime is a San Francisco–based shared electric vehicle company that operates e-scooters and e-bikes across more than 280 cities in 30+ countries. Riders unlock and pay for vehicles through the Lime mobile app; cities and transit agencies receive operational data via standardized public feeds. Lime publishes per-city public GBFS (General Bikeshare Feed Specification) 2.2 feeds covering system information, station information, station status, free (dockless) bike status, and vehicle types under the Lime Public GBFS Terms. Lime also publishes MDS Extensions on GitHub — an open-source aggregation layer that sits on top of the MDS Provider standard for sharing k-anonymized operational data with regulators. There is no public, commercially licensable rider/booking API; the rider-facing endpoints at web-production.lime.bike are private to the Lime app. Integrations with trip-planning surfaces (Google Maps, Uber, Moovit, Citymapper) and city permit dashboards are delivered through the
  GBFS and MDS feeds.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lime.png
json_schemas:
- name: FreeBikeStatusFeed
  property_count: 4
  slug: lime-free-bike-status-feed
- name: GbfsDiscovery
  property_count: 4
  slug: lime-gbfs-discovery
- name: StationInformationFeed
  property_count: 4
  slug: lime-station-information-feed
- name: StationStatusFeed
  property_count: 4
  slug: lime-station-status-feed
- name: SystemInformationFeed
  property_count: 4
  slug: lime-system-information-feed
- name: VehicleTypesFeed
  property_count: 4
  slug: lime-vehicle-types-feed
jsonld:
- class_count: 5
  name: Lime Context
  property_count: 23
  slug: lime-context
layout: provider
modified: '2026-10-06'
name: Lime
nav: Providers
network: true
overview: 'Lime publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Free Bike Status API, Gbfs.json API, Station Information API, and 3 more. Tagged areas include Shared Mobility, Micromobility, Electric Scooters, Electric Bikes, and E-Bikes.


  The Lime catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lime''s developer surface includes engineering blog, support, and 32 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Lime API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: lime-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 39.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.16
  coverage:
    artifact_dirs: 25
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 45.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 43.5
    contract_governance: 22.0
    contract_quality: 65.5
    developer_ergonomics: 16.3
    discoverability: 69.6
    operational_transparency: 14.3
  previous_composite: 42.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/lime/lime-2026-06-20T184529.png
security:
- kind: domain-security
  name: Lime Domain Security
  slug: lime-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Lime Vulnerability Disclosure
  slug: lime-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lime
tags:
- Shared Mobility
- Micromobility
- Electric Scooters
- Electric Bikes
- E-Bikes
- E-Scooter
- Transportation
- Urban Mobility
- GBFS
- MDS
- Smart Cities
- Transit
- Mobility
website: https://www.li.me
---
