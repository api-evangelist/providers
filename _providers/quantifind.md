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
- group: auth
  href: https://artifacts.apis.io/quantifind/security/quantifind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantifind-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quantifind.com/
- group: company
  title: ''
  type: Blog
  url: https://www.quantifind.com/resource-type/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.quantifind.com/feed/
- group: start
  title: ''
  type: Login
  url: https://signum.quantifind.com/
- group: operate
  title: ''
  type: Support
  url: https://www.quantifind.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quantifind.com/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://www.quantifind.com/about/
- group: other
  href: https://artifacts.apis.io/quantifind/privacy/quantifind-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quantifind-privacy-policy.yml
created: '2026-07-17'
description: Quantifind is a financial crimes automation company founded in 2009 by physicists Ari Tuchman and John Stockton to extract meaningful risk signals from large, unstructured datasets. Its flagship SaaS platform, Graphyte, applies machine learning, natural language processing, and entity resolution to anti-money laundering (AML) and know-your-customer (KYC) compliance. Graphyte spans watchlist and sanctions screening, adverse media screening, enhanced due diligence, credit risk, and investigations, and is delivered through GraphyteSearch (an investigation application), GraphyteQueue (an AI-native case manager), GraphyteAPI (a synchronous REST risk-assessment API), and GraphyteBatch (batch screening). Quantifind serves Tier 1 and regional banks, digital banks, Fortune 50 companies, and federal and defense agencies, and integrates with case-management systems such as Oracle FCCM. Backed by a16z.
image: https://www.quantifind.com/wp-content/uploads/2024/06/new-embed-preview.jpeg
layout: provider
modified: '2026-07-20'
name: Quantifind
nav: Providers
network: true
overview: 'Quantifind is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Crime, AML, KYC, and Compliance.


  Quantifind''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.35
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quantifind/quantifind-2026-09-02T152610.png
security:
- kind: domain-security
  name: Quantifind Domain Security
  slug: quantifind-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quantifind
tags:
- Company
- Financial Crime
- AML
- KYC
- Compliance
- Risk Intelligence
- Sanctions Screening
- Adverse Media
- Entity Resolution
- Machine Learning
website: https://www.quantifind.com/
---
