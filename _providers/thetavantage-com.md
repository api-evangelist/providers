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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/thetavantage-com/plans/thetavantage-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thetavantage-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/thetavantage-com/cli/thetavantage-com-cli.yml
  title: ''
  type: CLI
  url: cli/thetavantage-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/thetavantage-com/llms/thetavantage-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thetavantage-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/thetavantage-com/well-known/thetavantage-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thetavantage-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/thetavantage-com/hosts/thetavantage-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thetavantage-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thetavantage-com/vendors/thetavantage-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thetavantage-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thetavantage.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thetavantage.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://thetavantage.com/TEAM/max-pain
- group: auth
  href: https://artifacts.apis.io/thetavantage-com/security/thetavantage-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thetavantage-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thetavantage.com/
- group: docs
  title: ''
  type: Documentation
  url: https://thetavantage.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://api.thetavantage.com/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://thetavantage.com/docs/pages-and-plans
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://thetavantage.com/docs/overview
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Theta Vantage provides advanced options market analytics, delivering dealer gamma, vanna, and charm exposure for major indices such as SPX, SPY, and QQQ. Users can view call and put walls, zero‑gamma zones, max pain levels, and expected price moves for any optionable ticker, enabling sophisticated trading strategies and risk assessment.
image: https://thetavantage.com/og/site.png
layout: provider
modified: '2026-11-26'
name: Theta Vantage
nav: Providers
network: true
overview: 'Theta Vantage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Gamma Exposure and Market Data.


  Theta Vantage''s developer surface includes CLI, documentation, API reference, pricing, and 10 more developer resources.'
plans:
- name: Theta Vantage Plans Pricing
  plan_count: 2
  slug: thetavantage-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.6
      score: 15.4
      weight: 0.15
    base: 17.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.1
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Theta Vantage Domain Security
  slug: thetavantage-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: thetavantage-com
tags:
- Gamma Exposure
- Market Data
website: https://thetavantage.com/
---
