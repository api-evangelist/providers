---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 3
apis:
- description: Stifel Bank account data accessible via Finicity (Mastercard) open banking aggregation API, enabling third-party applications to retrieve account balances, transaction history, and investment portfoli
  name: Stifel Bank Finicity Integration
  slug: stifel-bank-finicity
- description: Stifel Trust Company account data accessible via Plaid open banking aggregation API, enabling third-party applications to access financial account data through standardized connectivity.
  name: Stifel Bank Plaid Integration
  slug: stifel-bank-plaid
- description: Stifel Wealth Tracker is a client-facing portfolio management portal enabling investors to monitor account performance, holdings, and financial activity online.
  name: Stifel Wealth Tracker
  slug: stifel-wealth-tracker
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/stifel-financial/plans/stifel-financial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stifel-financial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stifel-financial/rate-limits/stifel-financial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stifel-financial-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stifel-financial/finops/stifel-financial-finops.yml
  title: ''
  type: FinOps
  url: finops/stifel-financial-finops.yml
- group: auth
  href: https://artifacts.apis.io/stifel-financial/security/stifel-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stifel-financial-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stifel-financial
- group: company
  title: ''
  type: Website
  url: https://www.stifel.com
- group: other
  title: ''
  type: Technology
  url: https://www.choosestifel.com/technology/
- group: other
  title: ''
  type: Open Banking Tracker
  url: https://www.openbankingtracker.com/provider/stifel-bank-personal/apis
- group: company
  title: ''
  type: Blog
  url: https://www.stifel.com/rss/headlines
created: '2026-05-02'
description: Stifel Financial is a financial services holding company whose subsidiaries provide securities brokerage, investment banking, trading, investment advisory, and related financial services to individual investors, corporations, and government entities. Stifel bank accounts are accessible via open banking data aggregators including Plaid and Finicity (Mastercard) for third-party financial applications.
finops:
- has_sources: true
  method: generated
  name: Stifel Financial Finops
  primary_unit: ''
  service_category: Financial Services
  slug: stifel-financial-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stifel-financial.png
jsonld:
- class_count: 13
  name: Stifel Financial Context
  property_count: 0
  slug: stifel-financial-context
layout: provider
modified: '2026-05-02'
name: Stifel Financial
nav: Providers
network: true
overview: 'Stifel Financial is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Wealth Management, Investment Banking, Open Banking, and Financial Services.


  The Stifel Financial catalog on APIs.io includes 1 JSON-LD context.


  Stifel Financial''s developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: Stifel Financial Plans Pricing
  plan_count: 1
  slug: stifel-financial-plans-pricing
press:
- date: ''
  title: 2025 Annual Report
  url: https://www.stifel.com/docs/pdf/investorrelations/annualreports/annual2025.pdf
- date: ''
  title: Chen X. Na - Stifel Financial Corp.
  url: https://www.linkedin.com/in/chen-x-na-26b9867
- date: ''
  title: Schwab, Raymond James, Stifel drop as AI stirs concerns ...
  url: https://www.investing.com/news/stock-market-news/schwab-raymond-james-stifel-drop-as-ai-stirs-concerns-over-advisory-models-4497514
- date: ''
  title: Autonomy 2.0
  url: https://stifelinstitutional.com/iris/autonomy-2-0/
- date: ''
  title: Stifel CEO 'not comfortable' with AI replacing advisor ...
  url: https://www.investmentnews.com/independent-broker-dealers/stifel-ceo-not-comfortable-with-ai-replacing-advisor-judgement/266281
random_paper: 25
rate_limits:
- limit_count: 1
  name: Stifel Financial Rate Limits
  slug: stifel-financial-rate-limits
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.08
      facet: regulatory
      mean: 20.4
      score: 6.5
      weight: 0.15
    base: 13.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.14
  coverage:
    artifact_dirs: 13
    catalog_earned: 47.0
    catalog_earned_first_party: 0.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stifel-financial/stifel-financial-2026-06-20T194550.png
security:
- kind: domain-security
  name: Stifel Financial Domain Security
  slug: stifel-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: stifel-financial
tags:
- Finance
- Wealth Management
- Investment Banking
- Open Banking
- Financial Services
- Fortune 1000
website: https://www.stifel.com
---
