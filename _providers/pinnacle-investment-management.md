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
  href: https://artifacts.apis.io/pinnacle-investment-management/llms/pinnacle-investment-management-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pinnacle-investment-management-llms.txt
- group: other
  href: https://artifacts.apis.io/pinnacle-investment-management/hosts/pinnacle-investment-management-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pinnacle-investment-management-hosts.yml
- group: other
  href: https://artifacts.apis.io/pinnacle-investment-management/vendors/pinnacle-investment-management-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pinnacle-investment-management-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pinnacle-investment-management/security/pinnacle-investment-management-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinnacle-investment-management-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pinnacleinvestment.com/
- group: company
  title: ''
  type: About
  url: https://pinnacleinvestment.com/about/
- group: company
  title: ''
  type: Blog
  url: https://pinnacleinvestment.com/eu/news
- group: operate
  title: ''
  type: Support
  url: https://pinnacleinvestment.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://pinnacleinvestment.com/login/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pinnacleinvestment.com/privacy-policy/
- group: other
  title: ''
  type: Disclaimer
  url: https://pinnacleinvestment.com/disclaimer/
- group: company
  title: ''
  type: InvestorRelations
  url: https://pinnacleinvestment.com/shareholders/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pinnacle-investment-management/
- group: other
  href: https://artifacts.apis.io/pinnacle-investment-management/privacy/pinnacle-investment-management-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pinnacle-investment-management-privacy-policy.yml
created: '2026-10-22'
description: 'Pinnacle Investment Management Group Limited (ASX: PNI) is an Australian-headquartered global multi-affiliate investment management firm that provides distribution, infrastructure and capital to leading boutique asset managers. Its site reports 19 affiliate fund managers and $229.4 billion in funds under management (at 100% of affiliate FUM, 30 June 2026), with funds, exchange-listed products and managed accounts offered across Australia/New Zealand, the UK/Europe, the USA and Canada. No public developer API is advertised on its website.'
image: https://pinnacleinvestment.com/wp-content/uploads/2021/02/Pinnacle_Main_Logo_DarkBlue@4x.webp
layout: provider
modified: '2026-10-22'
name: Pinnacle Investment Management
nav: Providers
network: true
overview: 'Pinnacle Investment Management is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investment Management, Asset Management, Financial Services, and Funds Management.


  Pinnacle Investment Management''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.41
  coverage:
    artifact_dirs: 13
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pinnacle-investment-management/pinnacle-investment-management-2026-11-03T141231.png
security:
- kind: domain-security
  name: Pinnacle Investment Management Domain Security
  slug: pinnacle-investment-management-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pinnacle-investment-management
tags:
- Company
- Investment Management
- Asset Management
- Financial Services
- Funds Management
- Australia
- ASX Listed
website: https://pinnacleinvestment.com/
---
