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
  href: https://artifacts.apis.io/premier-investments/hosts/premier-investments-hosts.yml
  title: ''
  type: Hosts
  url: hosts/premier-investments-hosts.yml
- group: auth
  href: https://artifacts.apis.io/premier-investments/security/premier-investments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/premier-investments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.premierinvestments.com.au/
- group: company
  title: ''
  type: AboutUs
  url: https://www.premierinvestments.com.au/about-us/
- group: other
  title: ''
  type: Brands
  url: https://www.premierinvestments.com.au/our-brands/
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.premierinvestments.com.au/financial-results/
- group: company
  title: ''
  type: News
  url: https://www.premierinvestments.com.au/asx-announcements-2/
- group: operate
  title: ''
  type: Support
  url: https://www.premierinvestments.com.au/contact-us/
- group: other
  title: ''
  type: RSSFeed
  url: https://www.premierinvestments.com.au/feed/
created: '2026-10-22'
description: Premier Investments Limited is an Australian public company limited by shares, listed on the Australian Securities Exchange (ASX) since 15 December 1987. It was established as an investment vehicle to maximise growth in capital returns to shareholders through the acquisition of controlling or strategic shareholdings in premier Australian companies, with a particular focus on retailing, importing and distributing. Its corporate site publishes investor information, financial results, annual reports, ASX announcements and board policies; no public developer API or documentation was found on it.
image: https://www.premierinvestments.com.au/wp-content/uploads/2025/01/Peter-Alexander-in-White-City.jpg
layout: provider
modified: '2026-10-22'
name: Premier Investments
nav: Providers
network: true
overview: 'Premier Investments is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Investment, ASX Listed, and Australia.


  Premier Investments'' developer surface includes product news, support, and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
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
  previous_composite: 4.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/premier-investments/premier-investments-2026-11-03T141437.png
security:
- kind: domain-security
  name: Premier Investments Domain Security
  slug: premier-investments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: premier-investments
tags:
- Company
- Retail
- Investment
- ASX Listed
- Australia
- Importing
- Distribution
website: https://www.premierinvestments.com.au/
---
