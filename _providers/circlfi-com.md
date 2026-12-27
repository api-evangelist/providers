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
  href: https://artifacts.apis.io/circlfi-com/llms/circlfi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/circlfi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/circlfi-com/hosts/circlfi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/circlfi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/circlfi-com/vendors/circlfi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/circlfi-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://circlfi.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://circlfi.com/blog/
- group: auth
  href: https://artifacts.apis.io/circlfi-com/security/circlfi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/circlfi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://circlfi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://circlfi.com/methodology/
- group: commercial
  title: ''
  type: Pricing
  url: https://circlfi.com/choose-plan/
- group: other
  href: https://artifacts.apis.io/circlfi-com/privacy/circlfi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/circlfi-com-privacy-policy.yml
coverage:
  checked: '2026-11-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found; only an MCP endpoint returned 405.
  evidence:
  - status: 405
    url: https://circlfi.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: CirclFi provides an institutional-grade equity valuation engine that evaluates over 5,800 US-listed stocks daily using 13 advanced financial models, including Bayesian DCF, Monte Carlo simulations, and earnings power value. The platform aggregates SEC EDGAR data, macroeconomic indicators, and news sentiment to generate consensus intrinsic values, quality scores, and value‑trap flags, offering both free and paid subscription tiers for individuals and institutions.
image: https://circlfi.com/assets/og-default.png
layout: provider
modified: '2026-11-03'
name: CirclFi
nav: Providers
network: true
overview: 'CirclFi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Valuation, Stocks, Equity, and Analytics.


  CirclFi''s developer surface includes engineering blog, documentation, pricing, and 7 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 12.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.58
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/circlfi-com/circlfi-com-2026-12-08T200054.png
security:
- kind: domain-security
  name: CirclFi Domain Security
  slug: circlfi-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: circlfi-com
tags:
- Finance
- Valuation
- Stocks
- Equity
- Analytics
website: https://circlfi.com/
---
