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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: M1 Invest provides automated fractional share portfolio management using the Pies system, allowing users to set target allocations across stocks and ETFs with dynamic rebalancing, auto-invest, and div
  name: M1 Invest
  slug: m1-invest
- description: M1 Borrow provides a portfolio line of credit (margin loans) allowing users to borrow up to 50% of their eligible brokerage portfolio value at a competitive variable rate that tracks the Federal Funds
  name: M1 Borrow
  slug: m1-borrow
- description: M1 Earn offers high-yield cash accounts for individuals and joint account holders with 3.10% APY and FDIC insurance coverage up to $4.75 million aggregate through program banks, providing a secure, hi
  name: M1 Earn
  slug: m1-earn
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/m1-finance/security/m1-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/m1-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://m1.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.m1.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/m1finance
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/m1-finance
- group: company
  title: ''
  type: Blog
  url: https://m1.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://m1.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.m1.com/
- group: other
  title: ''
  type: X
  url: https://x.com/m1finance
- group: commercial
  href: https://artifacts.apis.io/m1-finance/plans/m1-finance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/m1-finance-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/m1-finance/rate-limits/m1-finance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/m1-finance-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/m1-finance/finops/m1-finance-finops.yml
  title: ''
  type: FinOps
  url: finops/m1-finance-finops.yml
created: 2026-06-13
description: M1 Finance is an automated investing platform offering fractional share portfolio management, smart money movement, margin borrowing, and integrated banking and credit features. The platform combines self-directed and automated investing through its Pies system, commission-free trading, a portfolio line of credit (M1 Borrow), high-yield cash accounts (M1 Earn), and a rewards credit card. M1 uses a GraphQL API gateway internally across 17+ microservices built on Scala and TypeScript to power its Finance Super App experience.
finops:
- has_sources: false
  method: generated
  name: M1 Finance Finops
  primary_unit: ''
  service_category: ''
  slug: m1-finance-finops
  template: true
graphqls:
- description: M1 Finance is a Finance Super App that uses a GraphQL API gateway internally across 17+ microservices built on Scala and TypeScript. The platform does not expose a public or partner-facing GraphQL API
  name: M1 Finance GraphQL API
  slug: m1-finance-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/m1-finance.png
layout: provider
modified: '2026-06-13'
name: M1 Finance
nav: Providers
network: true
overview: 'M1 Finance is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Investing, Fintech, Fractional Shares, Portfolio Management, and Robo-Advisor.


  M1 Finance''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: M1 Finance Plans Pricing
  plan_count: 1
  slug: m1-finance-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: M1 Finance Rate Limits
  slug: m1-finance-rate-limits
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.39
      facet: regulatory
      mean: 20.4
      score: 4.5
      weight: 0.15
    base: 24.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.98
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 11.6
    discoverability: 69.6
    operational_transparency: 19.0
  previous_composite: 22.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/m1-finance/m1-finance-2026-06-20T184822.png
security:
- kind: domain-security
  name: M1 Finance Domain Security
  slug: m1-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: m1-finance
tags:
- Investing
- Fintech
- Fractional Shares
- Portfolio Management
- Robo-Advisor
- Margin Loans
- Banking
- Automated Investing
- Finance Super App
- Wealth Management
website: https://m1.com/
---
