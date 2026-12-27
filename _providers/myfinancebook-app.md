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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/myfinancebook-app/llms/myfinancebook-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myfinancebook-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/myfinancebook-app/well-known/myfinancebook-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myfinancebook-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/myfinancebook-app/hosts/myfinancebook-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myfinancebook-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myfinancebook.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myfinancebook.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://myfinancebook.app/plans
- group: auth
  href: https://artifacts.apis.io/myfinancebook-app/security/myfinancebook-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myfinancebook-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myfinancebook.app/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://api.myfinancebook.app/mcp
  - status: 200
    url: https://myfinancebook.app/
  reason: no-developer-program
  state: none
created: '2026-11-18'
description: MyFinanceBook is an AI‑powered personal finance tracker that lets users import bank statements via CSV or PDF without any direct bank login. Users can review each transaction, categorize spending, and ask an AI assistant to summarize their finances. The service offers a free tier and paid plans, provides multi‑currency support, and emphasizes privacy by never storing bank credentials. It aims to simplify budgeting and expense tracking for individuals and small businesses.
image: https://myfinancebook.app/og-image-v3.png
layout: provider
modified: '2026-11-18'
name: MyFinanceBook
nav: Providers
network: true
overview: 'MyFinanceBook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Artificial Intelligence, Personal Finance, and Budgeting.


  MyFinanceBook''s developer surface includes pricing and 7 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 10.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MyFinanceBook Domain Security
  slug: myfinancebook-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: myfinancebook-app
tags:
- Company
- Finance
- Artificial Intelligence
- Personal Finance
- Budgeting
- Privacy
website: https://myfinancebook.app/
---
