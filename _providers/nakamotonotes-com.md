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
- description: Public API reference not found; provider only offers MCP and GraphQL behind auth.
  name: Nakamoto Notes API
  slug: nakamoto-notes-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nakamotonotes-com/llms/nakamotonotes-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nakamotonotes-com-llms.txt
- group: other
  href: https://artifacts.apis.io/nakamotonotes-com/hosts/nakamotonotes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nakamotonotes-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/nakamotonotes-com/security/nakamotonotes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nakamotonotes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nakamotonotes.com/
- group: company
  title: ''
  type: Blog
  url: https://nakamotonotes.com/blog
- group: operate
  title: ''
  type: Support
  url: https://nakamotonotes.com/support
- group: company
  title: ''
  type: Newsroom
  url: https://nakamotonotes.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nakamotonotes.com/privacy
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL spec is publicly accessible; GraphQL endpoint returns 401 and MCP requires POST.
  evidence:
  - status: timeout
    url: https://api.nakamotonotes.com/openapi.json
  - status: 401
    url: https://nakamotonotes.com/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nakamoto Notes is a professional Bitcoin analysis platform offering a comprehensive suite of technical indicators, market sentiment analysis, and personalized investment strategies. The service provides a mobile app and web dashboard that help users track Bitcoin market trends, evaluate investment opportunities, and stay informed with real‑time data and insights.
image: https://nakamotonotes.com/images/og-bitcoin-barometer.png
layout: provider
modified: '2026-11-19'
name: Nakamoto Notes
nav: Providers
network: true
overview: 'Nakamoto Notes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Bitcoin, Analytics, Finance, Mobile App, and Market Data.


  Nakamoto Notes'' developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.09
      facet: regulatory
      mean: 20.6
      score: 6.7
      weight: 0.15
    base: 9.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.63
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nakamoto Notes Domain Security
  slug: nakamotonotes-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nakamotonotes-com
tags:
- Bitcoin
- Analytics
- Finance
- Mobile App
- Market Data
website: https://nakamotonotes.com/
---
