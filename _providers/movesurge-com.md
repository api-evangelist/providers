---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/movesurge-com/plans/movesurge-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/movesurge-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/movesurge-com/llms/movesurge-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/movesurge-com-llms.txt
- group: other
  href: https://artifacts.apis.io/movesurge-com/hosts/movesurge-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/movesurge-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/movesurge-com/vendors/movesurge-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/movesurge-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://movesurge.com/accounts/login/
- group: auth
  href: https://artifacts.apis.io/movesurge-com/security/movesurge-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/movesurge-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://movesurge.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://movesurge.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://movesurge.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://movesurge.com/privacy/
- group: company
  title: ''
  type: About
  url: https://movesurge.com/about/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://movesurge.com/mcp
  - status: 200
    url: https://movesurge.com/
  reason: no-developer-program
  state: none
created: '2026-11-18'
description: MoveSurge provides real‑time market‑moving headlines and price reaction data for stocks and other assets. Users receive live news feeds, WhatsApp alerts, and detailed analysis of how headlines affect prices, with subscription plans starting at $199/month. The service claims to have never missed a major headline since 2006 and offers integrations such as a ChatGPT plugin.
image: https://movesurge.com/static/realtimenews/brand/movesurge/og_default.png?v=20260726-msdisc
layout: provider
modified: '2026-11-18'
name: MoveSurge
nav: Providers
network: true
overview: 'MoveSurge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Real-Time Data, Stock Market, News, and Alerts.


  MoveSurge''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: MoveSurge Plans Pricing
  plan_count: 1
  slug: movesurge-com-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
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
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MoveSurge Domain Security
  slug: movesurge-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: movesurge-com
tags:
- Finance
- Real-Time Data
- Stock Market
- News
- Alerts
website: https://movesurge.com/
---
