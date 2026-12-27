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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ctristack/llms/ctristack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ctristack-llms.txt
- group: agent
  href: https://artifacts.apis.io/ctristack/well-known/ctristack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ctristack-well-known.yml
- group: other
  href: https://artifacts.apis.io/ctristack/hosts/ctristack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ctristack-hosts.yml
- group: other
  href: https://artifacts.apis.io/ctristack/vendors/ctristack-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ctristack-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://augment.market/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://augment.market/privacy
- group: other
  title: ''
  type: Leadership
  url: https://augment.market/team
- group: docs
  title: ''
  type: Documentation
  url: https://dev.augment.market/
- group: auth
  href: https://artifacts.apis.io/ctristack/security/ctristack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ctristack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://augment.market/c/ctristack
- group: other
  href: https://artifacts.apis.io/ctristack/privacy/ctristack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ctristack-privacy-policy.yml
coverage:
  checked: '2026-10-11'
  detail: Login page at docs.augment.market renders JavaScript and provides no machine‑readable spec.
  evidence:
  - status: 200
    url: https://docs.augment.market/login?redirect=%2F
  reason: partner-login
  state: gated
created: '2026-10-11'
description: Ctristack is a private liquidity network platform that facilitates the buying and selling of private company shares. It aggregates market activity, trade sizes, and provides tools for investors to gain exposure to private companies without direct ownership. The service offers detailed company rankings, pulse updates on market trends, and integrates with various financial data sources to deliver actionable insights for both institutional and accredited investors.
layout: provider
modified: '2026-10-11'
name: Ctristack
nav: Providers
network: true
overview: 'Ctristack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Private Liquidity, Market Data, Investor, and Trading Platform.


  Ctristack''s developer surface includes documentation and 10 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.62
      facet: regulatory
      mean: 20.6
      score: 16.5
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.01
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ctristack/ctristack-2026-11-03T125732.png
security:
- kind: domain-security
  name: Ctristack Domain Security
  slug: ctristack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ctristack
tags:
- Company
- Private Liquidity
- Market Data
- Investor
- Trading Platform
website: https://augment.market/c/ctristack
---
