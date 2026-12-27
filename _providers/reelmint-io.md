---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for ReelMint video studio platform.
  name: ReelMint API
  slug: reelmint-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/reelmint-io/plans/reelmint-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reelmint-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/reelmint-io/llms/reelmint-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reelmint-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/reelmint-io/well-known/reelmint-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reelmint-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/reelmint-io/hosts/reelmint-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reelmint-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reelmint.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reelmint.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://reelmint.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://reelmint.io/press
- group: start
  title: ''
  type: Login
  url: https://reelmint.io/login
- group: company
  title: ''
  type: Blog
  url: https://reelmint.io/blog
- group: auth
  href: https://artifacts.apis.io/reelmint-io/security/reelmint-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reelmint-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reelmint.io/
coverage:
  checked: '2026-11-23'
  detail: Provider's docs pages are HTML without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files.
  evidence:
  - status: 200
    url: https://reelmint.io/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: 'ReelMint is an MCP‑first video studio: your AI agent (Claude, Cursor, Claude Code) can script, animate, narrate, and publish Shorts — every step is also an editable screen for you. The platform offers free starter videos, paid plans, and integrates with popular social channels.'
image: https://reelmint.io/marketing/brand/og-card.png
layout: provider
modified: '2026-11-22'
name: ReelMint
nav: Providers
network: true
overview: 'ReelMint is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Artificial Intelligence, Shorts, MCP, and Studio.


  ReelMint''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: ReelMint Plans Pricing
  plan_count: 2
  slug: reelmint-io-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 17.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.41
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 17.4
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ReelMint Domain Security
  slug: reelmint-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reelmint-io
tags:
- Video
- Artificial Intelligence
- Shorts
- MCP
- Studio
website: https://reelmint.io/
---
