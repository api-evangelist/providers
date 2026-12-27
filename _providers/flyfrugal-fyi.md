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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 22.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Fly Frugal Agentic Access
  operation_count: 14
  slug: flyfrugal-fyi-agentic-access
  summary_line: 14 operations
api_count: 1
apis:
- baseURL: https://flyfrugal.fyi
  baseurl_source: declared
  description: The Calendar API from Fly Frugal — 1 operation(s) for calendar.
  name: Fly Frugal Calendar API
  slug: flyfrugal-fyi-calendar-api
- baseURL: https://flyfrugal.fyi
  baseurl_source: declared
  description: The Catalog API from Fly Frugal — 1 operation(s) for catalog.
  name: Fly Frugal Catalog API
  slug: flyfrugal-fyi-catalog-api
- baseURL: https://flyfrugal.fyi
  baseurl_source: declared
  description: The Deals API from Fly Frugal — 1 operation(s) for deals.
  name: Fly Frugal Deals API
  slug: flyfrugal-fyi-deals-api
- baseURL: https://flyfrugal.fyi
  baseurl_source: declared
  description: The History API from Fly Frugal — 1 operation(s) for history.
  name: Fly Frugal History API
  slug: flyfrugal-fyi-history-api
- baseURL: https://flyfrugal.fyi
  baseurl_source: declared
  description: The Itineraries API from Fly Frugal — 2 operation(s) for itineraries.
  name: Fly Frugal Itineraries API
  slug: flyfrugal-fyi-itineraries-api
- baseURL: https://flyfrugal.fyi
  baseurl_source: declared
  description: The Weather API from Fly Frugal — 1 operation(s) for weather.
  name: Fly Frugal Weather API
  slug: flyfrugal-fyi-weather-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/flyfrugal-fyi/capabilities/flyfrugal-fyi-capability-edges.yml
  title: Fly Frugal Business Capability Map
  type: CapabilityMap
  url: capabilities/flyfrugal-fyi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flyfrugal-fyi/agentic-access/flyfrugal-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flyfrugal-fyi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/flyfrugal-fyi/rules/flyfrugal-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/flyfrugal-fyi-rules.yml
- group: design
  href: https://artifacts.apis.io/flyfrugal-fyi/json-ld/flyfrugal-fyi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flyfrugal-fyi-context.jsonld
- group: design
  href: https://artifacts.apis.io/flyfrugal-fyi/vocabulary/flyfrugal-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flyfrugal-fyi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flyfrugal-fyi/data-model/flyfrugal-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flyfrugal-fyi-data-model.yml
- group: design
  href: https://artifacts.apis.io/flyfrugal-fyi/errors/flyfrugal-fyi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flyfrugal-fyi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flyfrugal-fyi/conformance/flyfrugal-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flyfrugal-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flyfrugal-fyi/llms/flyfrugal-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flyfrugal-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/flyfrugal-fyi/hosts/flyfrugal-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flyfrugal-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/flyfrugal-fyi/vendors/flyfrugal-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flyfrugal-fyi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flyfrugal-fyi/security/flyfrugal-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flyfrugal-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flyfrugal.fyi/
- group: docs
  title: ''
  type: Documentation
  url: https://flyfrugal.fyi/docs
- group: docs
  title: ''
  type: APIReference
  url: https://flyfrugal.fyi/docs/openapi.yaml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flyfrugal.fyi/privacy
- group: operate
  title: ''
  type: Contact
  url: https://flyfrugal.fyi/contact
created: '2026-11-08'
description: Fly Frugal provides a public travel data API and MCP that offers read‑only access to flight deal previews, itinerary data, and verified savings. The service aggregates fare observations, compares them with price‑insight sources, and presents only deals verified as savings for the current day. It aims to help developers and AI assistants integrate flight‑deal data without authentication, while offering documentation, pricing, and contact pages on its site.
image: https://flyfrugal.fyi/og/deal.png
json_schemas:
- name: FlightDeal
  property_count: 20
  slug: flyfrugal-fyi-flight-deal
- name: ItineraryPreview
  property_count: 12
  slug: flyfrugal-fyi-itinerary-preview
jsonld:
- class_count: 3
  name: Flyfrugal Fyi Context
  property_count: 32
  slug: flyfrugal-fyi-context
layout: provider
modified: '2026-11-08'
name: Fly Frugal
nav: Providers
network: true
overview: 'Fly Frugal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Calendar API, Catalog API, Deals API, and 3 more. Tagged areas include Travel, Data, MCP, Flight Deals, and Company.


  The Fly Frugal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fly Frugal''s developer surface includes documentation, API reference, and 15 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Fly Frugal API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: flyfrugal-fyi-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 30.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.05
  coverage:
    artifact_dirs: 21
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 43.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 56.1
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 30.1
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
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/flyfrugal-fyi/flyfrugal-fyi-2026-12-08T210222.png
security:
- kind: domain-security
  name: Fly Frugal Domain Security
  slug: flyfrugal-fyi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flyfrugal-fyi
tags:
- Travel
- Data
- MCP
- Flight Deals
- Company
website: https://flyfrugal.fyi/
---
