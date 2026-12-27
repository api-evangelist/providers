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
  href: https://artifacts.apis.io/interactivebrokersgroup/llms/interactivebrokersgroup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/interactivebrokersgroup-llms.txt
- group: other
  href: https://artifacts.apis.io/interactivebrokersgroup/hosts/interactivebrokersgroup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/interactivebrokersgroup-hosts.yml
- group: other
  href: https://artifacts.apis.io/interactivebrokersgroup/vendors/interactivebrokersgroup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/interactivebrokersgroup-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.interactivebrokers.com/en/support/individuals.php?menu=B
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.interactivebrokers.com/en/accounts/legalDocuments/privacy.php
- group: commercial
  title: ''
  type: Pricing
  url: https://www.interactivebrokers.com/en/accounts/fees/pricing-interest-rates.php?menu=B
- group: company
  title: ''
  type: Newsroom
  url: https://www.interactivebrokers.com/campus/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.interactivebrokers.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InteractiveBrokers
- group: auth
  href: https://artifacts.apis.io/interactivebrokersgroup/security/interactivebrokersgroup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interactivebrokersgroup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.interactivebrokers.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.interactivebrokers.com
  - status: 403
    url: https://equityzen.com/company/interactivebrokersgroup
  reason: no-developer-program
  state: none
created: '2026-12-04'
description: Interactive Brokers LLC is a global electronic brokerage firm offering trading across multiple asset classes, including stocks, options, futures, forex, bonds, and funds. It provides a suite of APIs for market data, order routing, account management, and portfolio analytics, serving both retail and institutional clients. The company emphasizes low-cost trading, advanced technology, and robust regulatory compliance, with a presence in over 100 markets worldwide.
layout: provider
modified: '2026-12-04'
name: Interactive Brokers LLC
nav: Providers
network: true
overview: 'Interactive Brokers LLC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Brokerage, and Trading.


  Interactive Brokers LLC''s developer surface includes support, pricing, and 9 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.09
      facet: regulatory
      mean: 20.6
      score: 6.7
      weight: 0.15
    base: 11.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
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
screenshot: https://apis.io/screenshots/interactivebrokersgroup/interactivebrokersgroup-2026-12-08T220934.png
security:
- kind: domain-security
  name: Interactive Brokers LLC Domain Security
  slug: interactivebrokersgroup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: interactivebrokersgroup
tags:
- Company
- Finance
- Brokerage
- Trading
website: https://www.interactivebrokers.com
---
