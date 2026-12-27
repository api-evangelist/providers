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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Footdigest provides football data and notifications.
  name: Footdigest API
  slug: footdigest-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/footdigest-com/hosts/footdigest-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/footdigest-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://footdigest.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://footdigest.com/privacy
- group: auth
  href: https://artifacts.apis.io/footdigest-com/security/footdigest-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/footdigest-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://footdigest.com/
coverage:
  checked: '2026-11-08'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite documentation pages.
  evidence:
  - status: 200
    url: https://footdigest.com/world-cup-2026
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: 'footdigest-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://footdigest.com/og/world-cup-2026/sim.png
layout: provider
modified: '2026-11-08'
name: footdigest-com
nav: Providers
network: true
overview: footdigest-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Football and Tournament Simulator.
random_paper: 4
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 5.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.34
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 4.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: footdigest-com Domain Security
  slug: footdigest-com-domain-security
  summary_line: DMARC
slug: footdigest-com
tags:
- Football
- Tournament Simulator
website: https://footdigest.com/
---
