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
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/voya-financial/security/voya-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voya-financial-domain-security.yml
- group: company
  title: Voya Financial Website
  type: Website
  url: https://www.voya.com/
- group: company
  title: Investor Relations
  type: InvestorRelations
  url: https://investors.voya.com/
- group: other
  title: SEC EDGAR Filings
  type: DataFeed
  url: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001535778&type=&dateb=&owner=include&count=40
- group: other
  title: Yahoo Finance - VOYA
  type: MarketData
  url: https://finance.yahoo.com/quote/VOYA/
- group: build
  title: Plaid Open Banking Aggregator
  type: Integrations
  url: https://www.plaid.com/
- group: build
  title: Voya Financial GitHub
  type: GitHubOrganization
  url: https://github.com/voya-financial
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/voya-financial
created: '2025-02-08'
description: 'Voya Financial (NYSE: VOYA) is a leading health, wealth, and investment company serving approximately 14.7 million individual, workplace, and institutional clients. Voya specializes in retirement plans, group employee benefits, health savings accounts (HSAs), and investment management. Their myVoyage platform integrates financial wellness tools to help participants plan, invest, and protect their financial futures. Voya does not offer a public developer API but provides account connectivity through open banking aggregators such as Plaid.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/voya-financial.png
json_schemas:
- name: Voya Retirement Account
  property_count: 13
  slug: voya-retirement-account
jsonld:
- class_count: 0
  name: Voya Financial Context
  property_count: 6
  slug: voya-financial-context
layout: provider
modified: '2026-05-03'
name: Voya Financial
nav: Providers
network: true
overview: 'Voya Financial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Benefits, Finance, Fortune 500, Health Savings, and Investment Management.


  The Voya Financial catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
press:
- date: ''
  title: Learn how Voya Financial used AI and machine
  url: https://www.facebook.com/MicrosoftinBusiness/posts/learn-how-voya-financial-used-ai-and-machine-learning-to-transform-its-investmen/10159673606868393/
- date: ''
  title: Voya celebrates success of 24/7 chatbot and emerging ...
  url: https://www.theglobeandmail.com/investing/markets/stocks/VOYA/pressreleases/12061687/
- date: ''
  title: Voya Financial joins the Workday Wellness Partner ...
  url: https://www.businesswire.com/news/home/20250911276055/en/Voya-Financial-joins-the-Workday-Wellness-Partner-Program-to-enhance-employee-wellness-through-AI-powered-benefits
- date: ''
  title: Machine Intelligence Dynamic Global Equity
  url: https://institutional.voya.com/investment-capabilities/machine-intelligence-ai-driven/machine-intelligence-dynamic-global-equity
- date: ''
  title: Voya celebrates success of 24/7 chatbot and emerging ...
  url: https://www.voya.com/news/2022/11/voya-celebrates-success-247-chatbot-and-emerging-artificial-intelligence-capabilities
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Voya Financial — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: voya-financial-jsonschema-spectral-rules
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 9.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.6
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.3
    catalog_earned_first_party: 0.0
    catalog_gap: 79.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 9.8
    contract_quality: 7.9
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/voya-financial/voya-financial-2026-06-20T201145.png
security:
- kind: domain-security
  name: Voya Financial Domain Security
  slug: voya-financial-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: voya-financial
tags:
- Benefits
- Finance
- Fortune 500
- Health Savings
- Investment Management
- Retirement
- Employee Benefits
website: https://www.voya.com/
---
