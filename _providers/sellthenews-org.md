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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/sellthenews-org/llms/sellthenews-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sellthenews-org-llms.txt
- group: other
  href: https://artifacts.apis.io/sellthenews-org/hosts/sellthenews-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sellthenews-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/sellthenews-org/vendors/sellthenews-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sellthenews-org-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://sellthenews.org/catalyx/news/wsj-articles-oil-falls-amid-risk-off-sentiment-052bd101d9882072
- group: auth
  href: https://artifacts.apis.io/sellthenews-org/security/sellthenews-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sellthenews-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sellthenews.org/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://sellthenews.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Sell The News provides an AI‑driven market news platform that aggregates real‑time stock market data, news articles, and analysis from major financial outlets. Users can explore events, timelines, and AI‑generated summaries of market movements across equities, commodities, and macro‑economic indicators. The service offers live feeds, a time‑machine replay of past market days, and customizable dashboards for investors and analysts.
image: https://sellthenews.org/og.png?path=%2F&lang=en
layout: provider
modified: '2026-11-24'
name: Sell The News
nav: Providers
network: true
overview: Sell The News is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Finance, Market Data, and News.
random_paper: 11
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.64
      facet: regulatory
      mean: 20.6
      score: 3.0
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.07
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sell The News Domain Security
  slug: sellthenews-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: sellthenews-org
tags:
- Company
- Artificial Intelligence
- Finance
- Market Data
- News
website: https://sellthenews.org/
---
