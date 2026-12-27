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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/flycleaners/llms/flycleaners-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flycleaners-llms.txt
- group: other
  href: https://artifacts.apis.io/flycleaners/vendors/flycleaners-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flycleaners-vendors.yml
- group: other
  href: https://artifacts.apis.io/flycleaners/hosts/flycleaners-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flycleaners-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rinse.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rinse.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.rinse.com/press/
- group: start
  title: ''
  type: Login
  url: https://www.rinse.com/accounts/login/
- group: company
  title: ''
  type: Blog
  url: https://www.rinse.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: company
  href: https://www.rinse.com/dry-cleaning-laundry-service-new-york/
  title: ''
  type: Website
  url: https://www.rinse.com/dry-cleaning-laundry-service-new-york/?utm_source=flycleaners.com
- group: auth
  href: https://artifacts.apis.io/flycleaners/security/flycleaners-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flycleaners-domain-security.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 403
    url: https://www.rinse.com/mcp
  - status: 200
    url: https://www.rinse.com/dry-cleaning-laundry-service-new-york/?utm_source=flycleaners.com
  - status: null
    url: https://forgeglobal.com/flycleaners_stock/
  reason: partner-login
  state: gated
created: '2026-12-01'
description: FlyCleaners is a private company that operates a marketplace for buying and selling shares of private companies, including its own stock offering. The platform enables accredited investors and employees to trade equity in early‑stage firms, providing pricing data, transaction tools, and compliance resources. FlyCleaners leverages a secondary‑market model to bring liquidity to otherwise illiquid private‑company shares, aiming to democratize access while adhering to securities regulations.
layout: provider
modified: '2026-12-01'
name: FlyCleaners
nav: Providers
network: true
overview: 'FlyCleaners is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Private Equity, Trading, and Liquidity.


  FlyCleaners'' developer surface includes engineering blog and 10 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 20.6
      score: 8.1
      weight: 0.15
    base: 11.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.11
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
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flycleaners/flycleaners-2026-12-08T210216.png
security:
- kind: domain-security
  name: FlyCleaners Domain Security
  slug: flycleaners-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flycleaners
tags:
- Company
- Marketplace
- Private Equity
- Trading
- Liquidity
website: https://www.rinse.com/dry-cleaning-laundry-service-new-york/
---
