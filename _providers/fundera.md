---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Fundera by NerdWallet marketplace platform for comparing and applying for small business loan products, credit cards, and checking accounts. Provides a single application to prequalify across mult
  name: Fundera Marketplace
  slug: fundera-marketplace
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/fundera/security/fundera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fundera.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.fundera.com/business-loans
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/NerdWalletOSS
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fundera
- group: company
  title: ''
  type: Blog
  url: https://www.fundera.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fundera.com/business-loans
- group: operate
  title: ''
  type: StatusPage
  url: https://www.fundera.com
- group: other
  title: ''
  type: X
  url: https://x.com/fundera
- group: commercial
  href: https://artifacts.apis.io/fundera/plans/fundera-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fundera-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fundera/rate-limits/fundera-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fundera-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fundera/finops/fundera-finops.yml
  title: ''
  type: FinOps
  url: finops/fundera-finops.yml
created: '2026-06-13'
description: Fundera by NerdWallet is a small business financial guidance and lending marketplace platform that helps small business owners compare and access loan products, business credit cards, checking accounts, and financial health tools. Fundera connects borrowers with a vetted network of lenders offering SBA loans, term loans, lines of credit, equipment financing, invoice factoring, merchant cash advances, and commercial real estate loans. Acquired by NerdWallet in 2020, Fundera has secured over $5.4 billion in funds for more than 77,000 small businesses.
finops:
- has_sources: false
  method: generated
  name: Fundera Finops
  primary_unit: ''
  service_category: ''
  slug: fundera-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fundera.png
layout: provider
modified: '2026-06-13'
name: Fundera
nav: Providers
network: true
overview: 'Fundera is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Small Business, Business Loans, Financial Services, Lending Marketplace, and Credit Cards.


  Fundera''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Fundera Plans Pricing
  plan_count: 1
  slug: fundera-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Fundera Rate Limits
  slug: fundera-rate-limits
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.46
      facet: regulatory
      mean: 19.5
      score: 3.1
      weight: 0.15
    base: 13.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.6
  coverage:
    artifact_dirs: 9
    catalog_earned: 34.0
    catalog_earned_first_party: 0.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 19.0
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fundera/fundera-2026-10-11T185223.png
security:
- kind: domain-security
  name: Fundera Domain Security
  slug: fundera-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fundera
tags:
- Small Business
- Business Loans
- Financial Services
- Lending Marketplace
- Credit Cards
- SBA Loans
- NerdWallet
- Fintech
website: https://www.fundera.com
---
