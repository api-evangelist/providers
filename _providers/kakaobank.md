---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 5
apis:
- description: REST API for managing KakaoBank accounts including demand deposits, savings accounts, and group accounts. Provides access to account balances, transaction history, and account holder information for a
  name: KakaoBank Account Management API
  slug: account-management-api
- description: REST API enabling fund transfers between KakaoBank accounts and external bank accounts within South Korea's open banking network. Supports peer-to-peer transfers, interbank transfers, and overseas rem
  name: KakaoBank Transfer API
  slug: transfer-api
- description: REST API for loan origination and management including credit loans, business owner credit loans, and housing-related loans. Provides programmatic access to loan applications, repayment schedules, and
  name: KakaoBank Loan API
  slug: loan-api
- description: 'REST API providing alternative credit scoring capabilities powered by KakaoBank''s data-driven credit models. Integrates with partners such as NICE Credit to assess creditworthiness beyond traditional '
  name: KakaoBank Credit Scoring API
  slug: credit-scoring-api
- description: REST API connecting to South Korea's national open banking switchboard, enabling aggregated views of balances and transactions from multiple financial institutions. Supports real-time multi-account in
  name: KakaoBank Open Banking API
  slug: open-banking-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/kakaobank/security/kakaobank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kakaobank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kakaobank.com
- group: docs
  title: ''
  type: Documentation
  url: https://eng.kakaobank.com/products
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/kakaobank
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kakaobank
- group: company
  title: ''
  type: Blog
  url: https://tech.kakaobank.com
- group: commercial
  title: ''
  type: Pricing
  url: https://eng.kakaobank.com/products
- group: operate
  title: ''
  type: StatusPage
  url: https://www.kakaobank.com
- group: other
  title: ''
  type: X
  url: https://x.com/kakaobank
- group: commercial
  href: https://artifacts.apis.io/kakaobank/plans/kakaobank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kakaobank-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kakaobank/rate-limits/kakaobank-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kakaobank-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kakaobank/finops/kakaobank-finops.yml
  title: ''
  type: FinOps
  url: finops/kakaobank-finops.yml
created: '2026-06-13'
description: KakaoBank is South Korea's leading internet-only bank, offering REST APIs for account management, fund transfers, loans, credit scoring, and open banking data connectivity for the Korean market. Founded in 2016 and backed by Kakao Corp., KakaoBank serves over 26 million customers through a fully mobile and API-first digital banking platform.
finops:
- has_sources: false
  method: generated
  name: KakaoBank Finops
  primary_unit: ''
  service_category: ''
  slug: kakaobank-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kakaobank.png
layout: provider
modified: '2026-06-13'
name: KakaoBank
nav: Providers
network: true
overview: 'KakaoBank is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Finance, Open Banking, South Korea, and Fintech.


  KakaoBank''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: KakaoBank Plans Pricing
  plan_count: 3
  slug: kakaobank-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 4
  name: KakaoBank Rate Limits
  slug: kakaobank-rate-limits
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.89
      facet: regulatory
      mean: 20.4
      score: 1.1
      weight: 0.15
    base: 14.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kakaobank/kakaobank-2026-06-20T183912.png
security:
- kind: domain-security
  name: KakaoBank Domain Security
  slug: kakaobank-domain-security
  summary_line: no transport/DNS hardening detected
slug: kakaobank
tags:
- Banking
- Finance
- Open Banking
- South Korea
- Fintech
- Account Management
- Transfers
- Loans
- Credit Scoring
- Mobile Banking
website: https://www.kakaobank.com
---
