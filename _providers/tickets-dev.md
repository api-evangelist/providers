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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Tickets.dev Agentic Access
  operation_count: 5
  slug: tickets-dev-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.tickets.dev
  baseurl_source: declared
  description: The Capture API from Tickets.dev — 3 operation(s) for capture.
  name: Tickets.dev Capture API
  slug: tickets-dev-capture-api
- baseURL: https://api.tickets.dev
  baseurl_source: declared
  description: The Events API from Tickets.dev — 1 operation(s) for events.
  name: Tickets.dev Events API
  slug: tickets-dev-events-api
- baseURL: https://api.tickets.dev
  baseurl_source: declared
  description: The Health API from Tickets.dev — 1 operation(s) for health.
  name: Tickets.dev Health API
  slug: tickets-dev-health-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/tickets-dev/agentic-access/tickets-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tickets-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tickets-dev/plans/tickets-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tickets-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tickets-dev/rules/tickets-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/tickets-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/tickets-dev/json-ld/tickets-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tickets-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/tickets-dev/vocabulary/tickets-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tickets-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tickets-dev/data-model/tickets-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tickets-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/tickets-dev/errors/tickets-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tickets-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tickets-dev/conformance/tickets-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tickets-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tickets-dev/llms/tickets-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tickets-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/tickets-dev/well-known/tickets-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tickets-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/tickets-dev/hosts/tickets-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tickets-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/tickets-dev/packages/tickets-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/tickets-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/tickets-dev/packages/tickets-dev-packages.yml
  title: ''
  type: Packages
  url: packages/tickets-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tickets.dev/terms-of-service
- group: start
  title: ''
  type: Sandbox
  url: https://tickets.dev/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tickets.dev/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://tickets.dev/pricing
- group: auth
  href: https://artifacts.apis.io/tickets-dev/authentication/tickets-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tickets-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tickets-dev/security/tickets-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tickets-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tickets.dev
- group: docs
  title: ''
  type: Documentation
  url: https://tickets.dev/docs
created: '2026-11-10'
description: Tickets.dev provides a real‑time ticket scraping API that returns live inventory, pricing, fees, sections, rows, quantities and seat maps from major ticket marketplaces such as Ticketmaster, StubHub, SeatGeek and others. The service delivers a single normalized JSON schema for each event, enabling brokers, resellers, researchers and venues to build pricing tools, market research and inventory alerts without managing browser infrastructure.
image: https://tickets.dev/opengraph-image?876b64c5a84ee815
json_schemas:
- name: EventsPage
  property_count: 6
  slug: tickets-dev-events-page
- name: Health
  property_count: 3
  slug: tickets-dev-health
- name: Snapshot
  property_count: 21
  slug: tickets-dev-snapshot
- name: Sources
  property_count: 1
  slug: tickets-dev-sources
jsonld:
- class_count: 9
  name: Tickets Dev Context
  property_count: 58
  slug: tickets-dev-context
layout: provider
modified: '2026-11-10'
name: Tickets.dev
nav: Providers
network: true
overview: 'Tickets.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Capture API, Events API, and Health API. Tagged areas include Ticketing, Market Data, Pricing, Inventory, and Seat Maps.


  The Tickets.dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tickets.dev''s developer surface includes sandbox, pricing, authentication, documentation, and 17 more developer resources.'
plans:
- name: Tickets.dev Plans Pricing
  plan_count: 6
  slug: tickets-dev-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Tickets.dev API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: tickets-dev-rules
score:
  band: developing
  composite: 45.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    base: 45.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.72
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Tickets.dev Authentication
  slug: tickets-dev-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tickets.dev Domain Security
  slug: tickets-dev-domain-security
  summary_line: TLSv1.3
slug: tickets-dev
tags:
- Ticketing
- Market Data
- Pricing
- Inventory
- Seat Maps
- Resale
- Event
website: https://tickets.dev
---
