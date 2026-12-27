---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: cruise-itinerary-com Agentic Access
  operation_count: 24
  slug: cruise-itinerary-com-agentic-access
  summary_line: 24 operations · 1 acting
api_count: 1
apis:
- baseURL: https://cruise-itinerary.com
  baseurl_source: declared
  description: The Bulk exports API from cruise-itinerary-com — 2 operation(s) for bulk exports.
  name: cruise-itinerary-com Bulk exports API
  phrasing_intents:
  - id: listExports
    intent: List weekly itinerary exports
    question: What weekly itinerary exports are available?
  - id: downloadExport
    intent: Download an itinerary export file
    question: How do I download a gzipped CSV itinerary export?
  phrasing_ops: 2
  slug: cruise-itinerary-com-bulk-exports-api
- baseURL: https://cruise-itinerary.com
  baseurl_source: declared
  description: The Changes API from cruise-itinerary-com — 1 operation(s) for changes.
  name: cruise-itinerary-com Changes API
  phrasing_intents:
  - id: listChanges
    intent: List itinerary and fare changes
    question: What changed in cruise itineraries and fares between weekly loads?
  phrasing_ops: 1
  slug: cruise-itinerary-com-changes-api
- baseURL: https://cruise-itinerary.com
  baseurl_source: declared
  description: The Cruise Itinerary Data API API from cruise-itinerary-com — 0 operation(s) for cruise itinerary data api.
  name: cruise-itinerary-com Cruise Itinerary Data API
  slug: cruise-itinerary-com-cruise-itinerary-data-api-api
- baseURL: https://cruise-itinerary.com
  baseurl_source: declared
  description: The Price index API from cruise-itinerary-com — 2 operation(s) for price index.
  name: cruise-itinerary-com Price index API
  phrasing_intents:
  - id: getPriceIndexLatest
    intent: Get the latest cruise price index
    question: What is the latest cruise price index across all lines?
  - id: getPriceIndex
    intent: Get the cruise price index series
    question: Can I get the full price index series for one line?
  phrasing_ops: 2
  slug: cruise-itinerary-com-price-index-api
- baseURL: https://cruise-itinerary.com
  baseurl_source: declared
  description: The Reference data API from cruise-itinerary-com — 8 operation(s) for reference data.
  name: cruise-itinerary-com Reference data API
  phrasing_intents:
  - id: listLines
    intent: List cruise lines
    question: Which cruise lines are offered, and how many ships and sailings does each have?
  - id: getLine
    intent: Get a cruise line
    question: How many ships and sailings does a specific cruise line have?
  - id: listShips
    intent: List ships
    question: Which ships does a cruise line have?
  - id: getShip
    intent: Get a ship
    question: What are the details of one ship?
  - id: listPorts
    intent: List ports and scenic stops
    question: Which ports and scenic stops are on a cruise itinerary?
  - id: getPort
    intent: Get a port
    question: What are the details of one port?
  - id: listDestinations
    intent: List destinations
    question: What destinations are covered by the itinerary data?
  - id: listRegions
    intent: List top-level regions
    question: What are the 18 top-level regions?
  phrasing_ops: 8
  slug: cruise-itinerary-com-reference-data-api
- baseURL: https://cruise-itinerary.com
  baseurl_source: declared
  description: The Resolver API from cruise-itinerary-com — 1 operation(s) for resolver.
  name: cruise-itinerary-com Resolver API
  phrasing_intents:
  - id: resolve
    intent: Match a place name to a port, ship or line
    question: How do I find the port or ship that matches a name like Port Canaveral?
  - id: resolveBatch
    intent: Match many place names in one request
    question: Can I resolve up to 100 port or ship names in a single request?
  phrasing_ops: 2
  slug: cruise-itinerary-com-resolver-api
- baseURL: https://cruise-itinerary.com
  baseurl_source: declared
  description: The Sailings API from cruise-itinerary-com — 4 operation(s) for sailings.
  name: cruise-itinerary-com Sailings API
  phrasing_intents:
  - id: listSailings
    intent: Search upcoming sailings with fares
    question: What sailings are coming up on a given ship with fares under a price?
  - id: getSailing
    intent: Get a sailing's itinerary
    question: What is the day-by-day itinerary of a sailing?
  - id: getSailingPrices
    intent: Get a sailing's fare history
    question: How have the fares on a sailing changed over time?
  - id: getCruise
    intent: Get a cruise's product details
    question: What ship and stops does a cruise offer?
  phrasing_ops: 4
  slug: cruise-itinerary-com-sailings-api
- baseURL: https://cruise-itinerary.com
  baseurl_source: declared
  description: The Service API from cruise-itinerary-com — 2 operation(s) for service.
  name: cruise-itinerary-com Service API
  phrasing_intents:
  - id: getRoot
    intent: Get the service root
    question: What version and links does the itinerary service advertise?
  - id: getStatus
    intent: Check data freshness and load schedule
    question: When was the itinerary data last loaded and when is the next scheduled load?
  phrasing_ops: 2
  slug: cruise-itinerary-com-service-api
- baseURL: https://cruise-itinerary.com
  baseurl_source: declared
  description: The Ships and ports API from cruise-itinerary-com — 3 operation(s) for ships and ports.
  name: cruise-itinerary-com Ships and ports API
  phrasing_intents:
  - id: getShipSchedule
    intent: Get a ship's daily schedule
    question: Where is a ship scheduled each day, including sea days?
  - id: getPortCalendar
    intent: See a port's daily ship traffic
    question: Which ships call at a port each day?
  - id: getPortDay
    intent: Get one day's ships at a port
    question: Which ships called at a port on a given day?
  phrasing_ops: 3
  slug: cruise-itinerary-com-ships-and-ports-api
artifact_total: 35
asyncapis:
- description: ''
  name: Cruise Itinerary Com Webhooks
  slug: cruise-itinerary-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cruise-itinerary-com/capabilities/cruise-itinerary-com-capability-edges.yml
  title: cruise-itinerary-com Business Capability Map
  type: CapabilityMap
  url: capabilities/cruise-itinerary-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cruise-itinerary-com/agentic-access/cruise-itinerary-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cruise-itinerary-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cruise-itinerary-com/plans/cruise-itinerary-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cruise-itinerary-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cruise-itinerary-com/rules/cruise-itinerary-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cruise-itinerary-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cruise-itinerary-com/json-ld/cruise-itinerary-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cruise-itinerary-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cruise-itinerary-com/vocabulary/cruise-itinerary-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cruise-itinerary-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cruise-itinerary-com/asyncapi/cruise-itinerary-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cruise-itinerary-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cruise-itinerary-com/data-model/cruise-itinerary-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cruise-itinerary-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/cruise-itinerary-com/errors/cruise-itinerary-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cruise-itinerary-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cruise-itinerary-com/conformance/cruise-itinerary-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cruise-itinerary-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cruise-itinerary-com/well-known/cruise-itinerary-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cruise-itinerary-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cruise-itinerary-com/hosts/cruise-itinerary-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cruise-itinerary-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cruise-itinerary-com/vendors/cruise-itinerary-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cruise-itinerary-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://cruise-itinerary.com/account/webhooks
- group: start
  title: ''
  type: Login
  url: https://cruise-itinerary.com/login
- group: auth
  href: https://artifacts.apis.io/cruise-itinerary-com/authentication/cruise-itinerary-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cruise-itinerary-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cruise-itinerary-com/security/cruise-itinerary-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cruise-itinerary-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cruise-itinerary.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cruise-itinerary.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://cruise-itinerary.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cruise-itinerary.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cruise-itinerary.com/privacy
- group: commercial
  href: https://artifacts.apis.io/cruise-itinerary-com/terms/cruise-itinerary-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cruise-itinerary-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cruise-itinerary-com/privacy/cruise-itinerary-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cruise-itinerary-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cruise-itinerary-com/eligibility/cruise-itinerary-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cruise-itinerary-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cruise-itinerary-com/ai-preferences/cruise-itinerary-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cruise-itinerary-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cruise-itinerary-com/data-license/cruise-itinerary-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cruise-itinerary-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://cruise-itinerary.com/openapi.json
  - status: 401
    url: https://cruise-itinerary.com/mcp
  - status: 200
    url: https://cruise-itinerary.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Cruise Itinerary provides a public API delivering weekly updated cruise schedule, fare, and port data from 35 cruise lines. Users can query ships, itineraries, ports, and pricing via a simple JSON endpoint. The service is operated by Agile Travel Group, Inc. (doing business as Cruiseable) and offers free API keys with rate limits. Documentation, pricing, and legal terms are openly available.
finops:
- has_sources: true
  method: derived
  name: cruise-itinerary-com Finops
  primary_unit: subscription
  service_category: ''
  slug: cruise-itinerary-com-finops
  template: false
image: https://cruise-itinerary.com/assets/img/og.png?v=1791038565
json_schemas:
- name: ChangeEvent
  property_count: 14
  slug: cruise-itinerary-com-change-event
- name: Cruise
  property_count: 12
  slug: cruise-itinerary-com-cruise
- name: Destination
  property_count: 5
  slug: cruise-itinerary-com-destination
- name: ExportWeek
  property_count: 2
  slug: cruise-itinerary-com-export-week
- name: Line
  property_count: 4
  slug: cruise-itinerary-com-line
- name: ListMeta
  property_count: 5
  slug: cruise-itinerary-com-list-meta
- name: Meta
  property_count: 1
  slug: cruise-itinerary-com-meta
- name: PortDayDetail
  property_count: 10
  slug: cruise-itinerary-com-port-day-detail
- name: Port
  property_count: 9
  slug: cruise-itinerary-com-port
- name: PriceIndexPoint
  property_count: 14
  slug: cruise-itinerary-com-price-index-point
- name: ResolveBatchResult
  property_count: 3
  slug: cruise-itinerary-com-resolve-batch-result
- name: ResolveCandidate
  property_count: 5
  slug: cruise-itinerary-com-resolve-candidate
- name: Root
  property_count: 5
  slug: cruise-itinerary-com-root
- name: SailingDetail
  property_count: 16
  slug: cruise-itinerary-com-sailing-detail
- name: Sailing
  property_count: 15
  slug: cruise-itinerary-com-sailing
- name: Ship
  property_count: 15
  slug: cruise-itinerary-com-ship
- name: Status
  property_count: 3
  slug: cruise-itinerary-com-status
jsonld:
- class_count: 26
  name: Cruise Itinerary Com Context
  property_count: 96
  slug: cruise-itinerary-com-context
layout: provider
modified: '2026-10-30'
name: cruise-itinerary-com
nav: Providers
network: true
overview: 'cruise-itinerary-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Bulk exports API, Changes API, Cruise Itinerary Data API, and 6 more. Tagged areas include Company, Travel, Data, and Cruise.


  The cruise-itinerary-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  cruise-itinerary-com''s developer surface includes authentication, documentation, pricing, and 24 more developer resources.'
plans:
- name: cruise-itinerary-com Plans Pricing
  plan_count: 5
  slug: cruise-itinerary-com-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: cruise-itinerary-com Rate Limits
  slug: cruise-itinerary-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: cruise-itinerary-com API Rules
  rule_count: 18
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 2
  slug: cruise-itinerary-com-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.0
  coverage:
    artifact_dirs: 42
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 76.9
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cruise-itinerary-com/cruise-itinerary-com-2026-11-03T125703.png
security:
- kind: authentication
  name: cruise-itinerary-com Authentication
  slug: cruise-itinerary-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: cruise-itinerary-com Domain Security
  slug: cruise-itinerary-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cruise-itinerary-com
tags:
- Company
- Travel
- Data
- Cruise
website: https://cruise-itinerary.com/
---
