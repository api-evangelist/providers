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
    agent_card: conformant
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Pay‑per‑call market intelligence API for AI agents, offering routes for track records, data feeds and analyst queries.
  name: Vedetta x402 API
  slug: vedetta-x402-api
- description: Vedetta — pay-per-call market intelligence for AI agents, based on Korra (korra.finance). 23 routes = 1 FREE + 22 x402-paid. Start FREE with /v1/track-record (verifiable call log — mirrored on /sol/v1
  name: Vedetta x402 Gateway Api API
  slug: vedetta-x402-gateway-api-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/vedetta-dethboy-com/rules/vedetta-dethboy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vedetta-dethboy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vedetta-dethboy-com/json-ld/vedetta-dethboy-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vedetta-dethboy-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vedetta-dethboy-com/vocabulary/vedetta-dethboy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vedetta-dethboy-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vedetta-dethboy-com/data-model/vedetta-dethboy-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vedetta-dethboy-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vedetta-dethboy-com/errors/vedetta-dethboy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vedetta-dethboy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vedetta-dethboy-com/conformance/vedetta-dethboy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vedetta-dethboy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vedetta-dethboy-com/llms/vedetta-dethboy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vedetta-dethboy-com-llms.txt
- group: other
  href: https://artifacts.apis.io/vedetta-dethboy-com/a2a/vedetta-dethboy-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vedetta-dethboy-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vedetta-dethboy-com/well-known/vedetta-dethboy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vedetta-dethboy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vedetta-dethboy-com/hosts/vedetta-dethboy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vedetta-dethboy-com-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://vedetta.dethboy.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/vedetta-dethboy-com/security/vedetta-dethboy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vedetta-dethboy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vedetta.dethboy.com
- group: docs
  title: ''
  type: Documentation
  url: https://vedetta.dethboy.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://vedetta.dethboy.com/#pricing
- group: other
  title: ''
  type: Health
  url: https://vedetta.dethboy.com/health
created: '2026-12-02'
description: Vedetta provides korra.finance pay‑per‑call market intelligence for AI agents, offering descriptive research and data feeds on demand. It accepts USDC payments on Base and Solana networks and positions itself as a non‑financial‑advice resource for developers integrating market insights into AI applications.
image: https://vedetta.dethboy.com/social.jpg?v=9
jsonld:
- class_count: 2
  name: Vedetta Dethboy Com Context
  property_count: 6
  slug: vedetta-dethboy-com-context
layout: provider
modified: '2026-12-02'
name: Vedetta
nav: Providers
network: true
overview: 'Vedetta publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including x402 Gateway Api API, and 1 more. Tagged areas include Company, Artificial Intelligence, Market Intelligence, Pay-per-call, and Data Feed.


  The Vedetta catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vedetta''s developer surface includes API reference, documentation, pricing, and 13 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Vedetta API Rules
  rule_count: 47
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 6
  slug: vedetta-dethboy-com-rules
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 15.1
      score: 4.3
      weight: 0.15
    base: 25.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.5
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 47.7
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Vedetta Domain Security
  slug: vedetta-dethboy-com-domain-security
  summary_line: TLSv1.3
slug: vedetta-dethboy-com
tags:
- Company
- Artificial Intelligence
- Market Intelligence
- Pay-per-call
- Data Feed
website: https://vedetta.dethboy.com
---
