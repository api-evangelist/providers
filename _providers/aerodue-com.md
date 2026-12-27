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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: AeroDue Agentic Access
  operation_count: 12
  slug: aerodue-com-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://aerodue-aviation-intelligence-api.p.rapidapi.com
  baseurl_source: declared
  description: Read-only commercial API for approved aviation notices and their changes, airport and airline reference lookups, METAR/TAF aviation weather, FAA airport operational notices, airport, journey and conne
  name: AeroDue Aviation Intelligence API
  slug: aviation-intelligence-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/aerodue-com/agentic-access/aerodue-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aerodue-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/aerodue-com/rules/aerodue-com-rules.yml
  title: ''
  type: Spectral
  url: rules/aerodue-com-rules.yml
- group: design
  href: https://artifacts.apis.io/aerodue-com/json-ld/aerodue-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aerodue-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/aerodue-com/vocabulary/aerodue-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aerodue-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aerodue-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aerodue-com/data-model/aerodue-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aerodue-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/aerodue-com/conventions/aerodue-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aerodue-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aerodue-com/security/aerodue-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/aerodue-com-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/aerodue-com/lifecycle/aerodue-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/aerodue-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aerodue-com/lifecycle/aerodue-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aerodue-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aerodue-com/errors/aerodue-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aerodue-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aerodue-com/conformance/aerodue-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aerodue-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aerodue-com/llms/aerodue-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aerodue-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/aerodue-com/well-known/aerodue-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aerodue-com-security.txt
- group: auth
  href: https://artifacts.apis.io/aerodue-com/well-known/aerodue-com-aerodue-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aerodue-com-aerodue-security.txt
- group: agent
  href: https://artifacts.apis.io/aerodue-com/well-known/aerodue-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aerodue-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aerodue-com/hosts/aerodue-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aerodue-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aerodue-com/vendors/aerodue-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aerodue-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aerodue-com/authentication/aerodue-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aerodue-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.aerodue.com/
- group: auth
  href: https://artifacts.apis.io/aerodue-com/security/aerodue-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aerodue-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aerodue-com/security/aerodue-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aerodue-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.aerodue.com/en-gb/aviation-api/
- group: docs
  title: ''
  type: APIReference
  url: https://www.aerodue.com/en-gb/aviation-api/
- group: commercial
  title: ''
  type: Pricing
  url: https://rapidapi.com/lmnobr3/api/aerodue-aviation-intelligence-api/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aerodue.com/en-us/legal/#terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aerodue.com/en-us/legal/#privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.aerodue.com/en-us/media/
- group: company
  title: ''
  type: Blog
  url: https://www.aerodue.com/en-gb/journal/
- group: company
  title: ''
  type: Partners
  url: https://www.aerodue.com/en-us/partners/
created: '2026-12-17'
description: AeroDue is an independent aviation intelligence and passenger-rights site that tracks flights, airport and airline disruptions (strikes, works, weather, airspace and volcanic hazards) from official sources, and offers free alerts and compensation guidance in many language editions. Its commercial AeroDue Aviation Intelligence API, distributed through RapidAPI, exposes read-only aviation notices, change tracking, airport and airline references, aviation weather, FAA airport status, airport/journey/connection intelligence and historical reliability aggregates.
image: https://www.aerodue.com/aerodue-hero-aircraft.webp
json_schemas:
- name: AirportStatus
  property_count: 10
  slug: aerodue-com-airport-status
- name: AviationWeather
  property_count: 10
  slug: aerodue-com-aviation-weather
- name: CandidateConnection
  property_count: 16
  slug: aerodue-com-candidate-connection
- name: CandidateJourney
  property_count: 11
  slug: aerodue-com-candidate-journey
- name: Coverage
  property_count: 5
  slug: aerodue-com-coverage
- name: HistoricalReliability
  property_count: 12
  slug: aerodue-com-historical-reliability
jsonld:
- class_count: 28
  name: Aerodue Com Context
  property_count: 100
  slug: aerodue-com-context
layout: provider
modified: '2026-12-17'
name: AeroDue
nav: Providers
network: true
overview: 'AeroDue publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Aviation Intelligence API. Tagged areas include Aviation, Flight Disruptions, Airports, Airlines, and Travel.


  The AeroDue catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AeroDue''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, and 25 more developer resources.'
plans:
- name: AeroDue Plans Pricing
  plan_count: 0
  slug: aerodue-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: AeroDue Rate Limits
  slug: aerodue-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: AeroDue API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 3
  slug: aerodue-com-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 15.1
      score: 31.5
      weight: 0.15
    base: 43.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.04
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 32.0
    discoverability: 85.7
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: AeroDue Authentication
  slug: aerodue-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AeroDue Domain Security
  slug: aerodue-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: AeroDue Vulnerability Disclosure
  slug: aerodue-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: assess-journey
  slug: aerodue-com-assess-journey
  url: https://artifacts.apis.io/aerodue-com/skills/aerodue-com-assess-journey.md
- name: track-disruption-notices
  slug: aerodue-com-track-disruption-notices
  url: https://artifacts.apis.io/aerodue-com/skills/aerodue-com-track-disruption-notices.md
slug: aerodue-com
tags:
- Aviation
- Flight Disruptions
- Airports
- Airlines
- Travel
- Passenger Rights
- Weather
website: https://www.aerodue.com/
---
