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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: GeoArm Taxi Agentic Access
  operation_count: 4
  slug: geoarmtaxi-com-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://geoarmtaxi.com
  baseurl_source: declared
  description: The Agent Feedback API from GeoArm Taxi — 1 operation(s) for agent feedback.
  name: GeoArm Taxi Agent Feedback API
  slug: geoarmtaxi-com-agent-feedback-api
- baseURL: https://geoarmtaxi.com
  baseurl_source: declared
  description: The Bookings API from GeoArm Taxi — 2 operation(s) for bookings.
  name: GeoArm Taxi Bookings API
  slug: geoarmtaxi-com-bookings-api
- baseURL: https://geoarmtaxi.com
  baseurl_source: declared
  description: The Config API from GeoArm Taxi — 1 operation(s) for config.
  name: GeoArm Taxi Config API
  slug: geoarmtaxi-com-config-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/geoarmtaxi-com/capabilities/geoarmtaxi-com-capability-edges.yml
  title: GeoArm Taxi Business Capability Map
  type: CapabilityMap
  url: capabilities/geoarmtaxi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/geoarmtaxi-com/agentic-access/geoarmtaxi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/geoarmtaxi-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/geoarmtaxi-com/rules/geoarmtaxi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/geoarmtaxi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/geoarmtaxi-com/json-ld/geoarmtaxi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/geoarmtaxi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/geoarmtaxi-com/vocabulary/geoarmtaxi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/geoarmtaxi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/geoarmtaxi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/geoarmtaxi-com/data-model/geoarmtaxi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/geoarmtaxi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/geoarmtaxi-com/errors/geoarmtaxi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/geoarmtaxi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/geoarmtaxi-com/conformance/geoarmtaxi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geoarmtaxi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/geoarmtaxi-com/llms/geoarmtaxi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geoarmtaxi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/geoarmtaxi-com/well-known/geoarmtaxi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/geoarmtaxi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/geoarmtaxi-com/hosts/geoarmtaxi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geoarmtaxi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/geoarmtaxi-com/vendors/geoarmtaxi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/geoarmtaxi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geoarmtaxi.com/terms/
- group: auth
  href: https://artifacts.apis.io/geoarmtaxi-com/security/geoarmtaxi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geoarmtaxi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geoarmtaxi.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://geoarmtaxi.com/.well-known/agent-skills/index.json
created: '2026-11-09'
description: GeoArm Taxi provides daily minibus and taxi rides between Tbilisi and Yerevan, offering multiple vehicle types such as sedan, minivan, and minibus. Customers can book in seven languages, pay in cash, and enjoy fixed transparent pricing per passenger. The service includes airport transfers and multilingual support, catering to both locals and travelers seeking reliable cross‑border transportation.
image: https://geoarmtaxi.com/og.jpg
json_schemas:
- name: AgentFeedback
  property_count: 9
  slug: geoarmtaxi-com-agent-feedback
- name: BookingAccepted
  property_count: 9
  slug: geoarmtaxi-com-booking-accepted
- name: BookingRequest
  property_count: 16
  slug: geoarmtaxi-com-booking-request
- name: BookingStatus
  property_count: 7
  slug: geoarmtaxi-com-booking-status
- name: Config
  property_count: 5
  slug: geoarmtaxi-com-config
- name: FeedbackAccepted
  property_count: 2
  slug: geoarmtaxi-com-feedback-accepted
jsonld:
- class_count: 7
  name: Geoarmtaxi Com Context
  property_count: 40
  slug: geoarmtaxi-com-context
layout: provider
modified: '2026-11-09'
name: GeoArm Taxi
nav: Providers
network: true
overview: 'GeoArm Taxi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agent Feedback API, Bookings API, and Config API. Tagged areas include Transportation, Taxi, Minibus, Georgia, and Armenia.


  The GeoArm Taxi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: GeoArm Taxi API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: geoarmtaxi-com-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.33
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 67.3
    developer_ergonomics: 1.7
    discoverability: 83.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - armenia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/geoarmtaxi-com/geoarmtaxi-com-2026-12-08T211747.png
security:
- kind: domain-security
  name: GeoArm Taxi Domain Security
  slug: geoarmtaxi-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: geoarmtaxi-com-book-ride
  slug: geoarmtaxi-com-book-ride
  url: https://artifacts.apis.io/geoarmtaxi-com/skills/geoarmtaxi-com-book-ride.md
slug: geoarmtaxi-com
tags:
- Transportation
- Taxi
- Minibus
- Georgia
- Armenia
website: https://geoarmtaxi.com/
---
