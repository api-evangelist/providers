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
- description: Real‑time Telegram intent data platform API delivering live demand signals, market trends, and searchable listings.
  name: tgden API
  slug: tgden-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tgden-com/llms/tgden-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tgden-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tgden-com/hosts/tgden-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tgden-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tgden-com/vendors/tgden-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tgden-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://tgden.com/en/market/ru/security
- group: company
  title: ''
  type: Newsroom
  url: https://tgden.com/en/category/news
- group: start
  title: ''
  type: Login
  url: https://tgden.com/en/login
- group: other
  title: ''
  type: Leadership
  url: https://tgden.com/en/market/ae/management
- group: company
  title: ''
  type: Blog
  url: https://tgden.com/en/blog
- group: auth
  href: https://artifacts.apis.io/tgden-com/security/tgden-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tgden-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tgden.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tgden.com/en/api-docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tgden.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tgden.com/en/privacy
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found; only MCP JSON‑RPC is available.
  evidence:
  - status: 200
    url: https://tgden.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: tgden provides a real‑time Telegram intent data platform that aggregates and indexes millions of Telegram channels, chats, bots and listings. It offers an API delivering live demand signals, market trends, and searchable listings across multiple languages and regions. Users can query intent data for services, goods, jobs, real‑estate, and more, with pricing plans starting at $500 per month.
layout: provider
modified: '2026-11-25'
name: tgden
nav: Providers
network: true
overview: 'tgden is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Telegram, Data, Intents, and Real-Time.


  tgden''s developer surface includes engineering blog, documentation, and 11 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: tgden Domain Security
  slug: tgden-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tgden-com
tags:
- Telegram
- Data
- Intents
- Real-Time
website: https://tgden.com/
---
