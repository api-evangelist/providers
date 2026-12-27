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
- group: other
  href: https://artifacts.apis.io/national-fuel-gas/hosts/national-fuel-gas-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/national-fuel-gas-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.nationalfuel.com/news/national-fuel-declares-quarterly-dividend-15/
- group: auth
  href: https://artifacts.apis.io/national-fuel-gas/security/national-fuel-gas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-fuel-gas-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-fuel-gas-company
- group: company
  title: ''
  type: Website
  url: https://www.nationalfuel.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nationalfuel.com/corporate/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nationalfuel.com/corporate/web-privacy-policy/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.nationalfuelgas.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.nationalfuel.com/contact
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.nationalfuel.com/
  reason: no-developer-program
  state: none
created: '2026-03-24'
description: National Fuel Gas Company is a diversified energy company engaged in natural gas distribution, gas pipeline and storage, gas exploration and production, and energy marketing across the northeastern United States. It serves hundreds of thousands of residential, commercial and industrial customers, providing reliable natural gas service, maintaining extensive pipeline infrastructure, and supporting community initiatives. National Fuel Gas does not currently publish a documented public REST API or developer portal; customer information and operational disclosures are made available through its corporate website, investor relations channels, and FERC regulatory filings.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-fuel-gas.png
layout: provider
modified: '2026-04-28'
name: National Fuel Gas Company
nav: Providers
network: true
overview: National Fuel Gas Company is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Natural Gas, Utility, Fortune 1000, and Energy Infrastructure.
press:
- date: ''
  title: Document
  url: https://www.sec.gov/Archives/edgar/data/0000070145/000007014526000014/nfg-3312026xexhibit99x8k.htm
- date: ''
  title: National Fuel Gas great way to play AI boom
  url: https://gabelli.com/media/billionaire-investor-mario-gabelli-national-fuel-gas-great-way-to-play-ai-boom/
- date: ''
  title: News & Events - Press Releases
  url: https://investor.nationalfuelgas.com/news-and-events/press-releases/default.aspx
- date: ''
  title: National Fuel to Acquire CenterPoint's Ohio Natural Gas ...
  url: https://investor.nationalfuelgas.com/news-and-events/press-releases/press-releases-details/2025/National-Fuel-to-Acquire-CenterPoints-Ohio-Natural-Gas-Utility-Business/default.aspx
- date: ''
  title: National Fuel Gas furnishes Q1 2026 earnings release | NFG 8-K ...
  url: https://www.stocktitan.net/sec-filings/NFG/8-k-national-fuel-gas-co-reports-material-event-9b4c523a6a22.html
random_paper: 7
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.79
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.4
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 2.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/national-fuel-gas/national-fuel-gas-2026-06-20T190013.png
security:
- kind: domain-security
  name: National Fuel Gas Company Domain Security
  slug: national-fuel-gas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: national-fuel-gas
tags:
- Energy
- Natural Gas
- Utility
- Fortune 1000
- Energy Infrastructure
website: https://www.nationalfuel.com/
---
