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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Mubboo Flights Agentic Access
  operation_count: 5
  slug: mubboo-flights-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://mubboo.flights
  baseurl_source: declared
  description: The Context API from Mubboo Flights — 1 operation(s) for context.
  name: Mubboo Flights Context API
  slug: mubboo-flights-context-api
- baseURL: https://mubboo.flights
  baseurl_source: declared
  description: The Markdown API from Mubboo Flights — 1 operation(s) for markdown.
  name: Mubboo Flights Markdown API
  slug: mubboo-flights-markdown-api
- baseURL: https://mubboo.flights
  baseurl_source: declared
  description: The Routes API from Mubboo Flights — 2 operation(s) for routes.
  name: Mubboo Flights Routes API
  slug: mubboo-flights-routes-api
- baseURL: https://mubboo.flights
  baseurl_source: declared
  description: The Travel API from Mubboo Flights — 1 operation(s) for travel.
  name: Mubboo Flights Travel API
  slug: mubboo-flights-travel-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/mubboo-flights/capabilities/mubboo-flights-capability-edges.yml
  title: Mubboo Flights Business Capability Map
  type: CapabilityMap
  url: capabilities/mubboo-flights-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mubboo-flights/agentic-access/mubboo-flights-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mubboo-flights-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mubboo-flights/rules/mubboo-flights-rules.yml
  title: ''
  type: Spectral
  url: rules/mubboo-flights-rules.yml
- group: design
  href: https://artifacts.apis.io/mubboo-flights/json-ld/mubboo-flights-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mubboo-flights-context.jsonld
- group: design
  href: https://artifacts.apis.io/mubboo-flights/vocabulary/mubboo-flights-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mubboo-flights-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mubboo-flights/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mubboo-flights/data-model/mubboo-flights-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mubboo-flights-data-model.yml
- group: design
  href: https://artifacts.apis.io/mubboo-flights/errors/mubboo-flights-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mubboo-flights-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mubboo-flights/conformance/mubboo-flights-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mubboo-flights-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mubboo-flights/llms/mubboo-flights-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mubboo-flights-llms.txt
- group: agent
  href: https://artifacts.apis.io/mubboo-flights/well-known/mubboo-flights-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mubboo-flights-well-known.yml
- group: other
  href: https://artifacts.apis.io/mubboo-flights/hosts/mubboo-flights-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mubboo-flights-hosts.yml
- group: other
  href: https://artifacts.apis.io/mubboo-flights/vendors/mubboo-flights-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mubboo-flights-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://mubboo.flights/llms.txt
- group: auth
  href: https://artifacts.apis.io/mubboo-flights/security/mubboo-flights-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mubboo-flights-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mubboo.flights/
- group: docs
  title: ''
  type: Documentation
  url: https://mubboo.flights/au/guides
- group: company
  title: ''
  type: Blog
  url: https://mubboo.flights/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mubboo.flights/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mubboo.flights/terms
created: '2026-11-18'
description: Mubboo Flights is a flight search and comparison service that helps users find cheaper flights across airlines and booking providers. The platform does not handle bookings directly; instead, it redirects users to the chosen provider for payment and ticketing. It also offers hotel, car rental, and tour options, with a focus on transparent pricing and user-friendly search tools. The site provides detailed privacy and terms information, a blog with travel insights, and contact support for inquiries.
image: https://mubboo.flights/og-mubboo-flights-20260819.png
json_schemas:
- name: AirportSuggestion
  property_count: 5
  slug: mubboo-flights-airport-suggestion
- name: MonthlyPriceResponse
  property_count: 6
  slug: mubboo-flights-monthly-price-response
- name: PriceObservationResponse
  property_count: 3
  slug: mubboo-flights-price-observation-response
jsonld:
- class_count: 4
  name: Mubboo Flights Context
  property_count: 18
  slug: mubboo-flights-context
layout: provider
modified: '2026-11-18'
name: Mubboo Flights
nav: Providers
network: true
overview: 'Mubboo Flights publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Context API, Markdown API, Routes API, and 1 more. Tagged areas include Company, Flights, Travel, Search, and Comparison.


  The Mubboo Flights catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mubboo Flights'' developer surface includes API reference, documentation, engineering blog, and 17 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Mubboo Flights API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: mubboo-flights-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 38.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.18
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 40.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 61.3
    developer_ergonomics: 24.9
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Mubboo Flights Domain Security
  slug: mubboo-flights-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: compare-flights
  slug: compare-flights
  url: https://artifacts.apis.io/mubboo-flights/skills/compare-flights.md
slug: mubboo-flights
tags:
- Company
- Flights
- Travel
- Search
- Comparison
website: https://mubboo.flights/
---
