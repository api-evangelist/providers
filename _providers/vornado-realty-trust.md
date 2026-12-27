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
  href: https://artifacts.apis.io/vornado-realty-trust/security/vornado-realty-trust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vornado-realty-trust-domain-security.yml
- group: company
  title: Vornado Realty Trust Website
  type: Website
  url: https://www.vno.com/
- group: company
  title: Investor Relations
  type: InvestorRelations
  url: https://investors.vno.com/
- group: other
  title: SEC Filings
  type: DataFeed
  url: https://investors.vno.com/financial-information/sec-filings
- group: other
  title: SEC EDGAR Filings
  type: DataFeed
  url: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000899689&type=&dateb=&owner=include&count=40
- group: other
  title: Yahoo Finance - VNO
  type: MarketData
  url: https://finance.yahoo.com/quote/VNO/
- group: other
  title: Sustainability
  type: Report
  url: https://www.vno.com/sustainability
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/vornado-realty-trust
created: '2025-02-08'
description: 'Vornado Realty Trust (NYSE: VNO) is a fully integrated Real Estate Investment Trust (REIT) focused on owning and operating premier office and retail properties in New York City. With nearly 20 million square feet of office space and over 2.4 million square feet of Manhattan street retail, Vornado is among the largest commercial real estate companies in the United States. The company also owns residential units, marketplaces, and advertising signage in Times Square and Pennsylvania Station.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vornado-realty-trust.png
json_schemas:
- name: Vornado Property
  property_count: 12
  slug: vornado-property
jsonld:
- class_count: 0
  name: Vornado Realty Trust Context
  property_count: 7
  slug: vornado-realty-trust-context
layout: provider
modified: '2026-05-03'
name: Vornado Realty Trust
nav: Providers
network: true
overview: 'Vornado Realty Trust is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Commercial Real Estate, Fortune 500, New York City, REIT, and Real Estate.


  The Vornado Realty Trust catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
press:
- date: ''
  title: 0000899689-25-000004 | 10-K | iXBRL Viewer
  url: https://investors.vno.com/node/29076/ixbrl-viewer
- date: ''
  title: Vornado Realty Trust Eyes 2027 Earnings Rebound
  url: https://www.theglobeandmail.com/investing/markets/stocks/VNO/pressreleases/1758868/vornado-realty-trust-eyes-2027-earnings-rebound/
- date: ''
  title: Vornado Realty Trust Boosts Tenant Response Times with ...
  url: https://www.linkedin.com/posts/james-shaw-32260727_vornado-realty-trust-answers-tenants-30-activity-7434890584147795968-5_a7
- date: ''
  title: Meta Establishes New York City Retail Flagship at ...
  url: https://investors.vno.com/static-files/d1cc2699-d4b3-4f36-a2a8-503b94b48668
- date: ''
  title: 'Vornado Realty: Valued On Depressed Earnings, Not ...'
  url: https://seekingalpha.com/article/4899203-vornado-realty-valued-on-depressed-earnings-not-stabilized-noi
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vornado Realty Trust — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: vornado-realty-trust-jsonschema-spectral-rules
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 7.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.74
  coverage:
    artifact_dirs: 11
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vornado-realty-trust/vornado-realty-trust-2026-06-20T201136.png
security:
- kind: domain-security
  name: Vornado Realty Trust Domain Security
  slug: vornado-realty-trust-domain-security
  summary_line: TLSv1.2 · DMARC
slug: vornado-realty-trust
tags:
- Commercial Real Estate
- Fortune 500
- New York City
- REIT
- Real Estate
website: https://www.vno.com/
---
