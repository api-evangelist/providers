---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for BenAwf platform (access gated behind sign‑in).
  name: BenAwf API
  slug: benawf-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/benawf-com/llms/benawf-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/benawf-com-llms.txt
- group: other
  href: https://artifacts.apis.io/benawf-com/hosts/benawf-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/benawf-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/benawf-com/vendors/benawf-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/benawf-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://benawf.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://benawf.com/privacy
- group: auth
  href: https://artifacts.apis.io/benawf-com/security/benawf-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/benawf-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://benawf.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://benawf.com/get-started
- group: operate
  title: ''
  type: Support
  url: https://benawf.com/faq
- group: commercial
  href: https://artifacts.apis.io/benawf-com/terms/benawf-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/benawf-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/benawf-com/privacy/benawf-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/benawf-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/benawf-com/eligibility/benawf-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/benawf-com-eligibility.yml
coverage:
  checked: '2026-11-02'
  detail: API documentation requires sign‑in, no public contract found.
  evidence:
  - status: 200
    url: https://benawf.com/integrations
  reason: auth-required
  state: gated
created: '2026-11-02'
description: The workbench for AI-assisted trading. Write strategies in plain language, backtest them against real market history, version every experiment, and deploy to paper-first sessions when the evidence holds up. Live venue trading is beta.
image: https://benawf.com/og-image.png
layout: provider
modified: '2026-11-02'
name: BenAwf
nav: Providers
network: true
overview: 'BenAwf is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Trading, Finance, Platform, and Strategy.


  BenAwf''s developer surface includes getting-started guide, support, and 10 more developer resources.'
plans:
- name: BenAwf Plans Pricing
  plan_count: 0
  slug: benawf-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: BenAwf Rate Limits
  slug: benawf-com-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.22
      facet: regulatory
      mean: 20.6
      score: 12.5
      weight: 0.15
    base: 15.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.02
  coverage:
    artifact_dirs: 23
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BenAwf Authentication
  slug: benawf-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: BenAwf Domain Security
  slug: benawf-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: benawf-com
tags:
- Artificial Intelligence
- Trading
- Finance
- Platform
- Strategy
- Backtesting
website: https://benawf.com/
---
