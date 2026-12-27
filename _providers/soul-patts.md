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
  href: https://artifacts.apis.io/soul-patts/hosts/soul-patts-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soul-patts-hosts.yml
- group: auth
  href: https://artifacts.apis.io/soul-patts/security/soul-patts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soul-patts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soulpatts.com.au/
- group: company
  title: ''
  type: Newsroom
  url: https://soulpatts.com.au/news
- group: company
  title: ''
  type: InvestorRelations
  url: https://soulpatts.com.au/investor-centre/investor-overview
- group: operate
  title: ''
  type: Contact
  url: https://soulpatts.com.au/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soulpatts.com.au/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/washington-h-soul-pattinson/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCtY6GtHJN_vAOlDMhKSWM5g
created: '2026-10-22'
description: Soul Patts (Washington H. Soul Pattinson and Company Limited, incorporated 21 January 1903 and listed on the Sydney Stock Exchange, now the ASX) is an Australian diversified investment house. With origins in owning and operating Australian pharmacies, it invests across listed equities, private companies, private credit and real assets. Its public website (soulpatts.com.au) offers company, investor-centre, governance and news pages; no public developer API, API documentation or developer portal was found on its site.
image: https://www.datocms-assets.com/104850/1699937727-favicon.svg
layout: provider
modified: '2026-10-22'
name: Soul Patts
nav: Providers
network: true
overview: 'Soul Patts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investment, Financial Services, Australia, and ASX Listed.


  Soul Patts'' developer surface includes YouTube channel and 8 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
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
  previous_composite: 5.5
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/soul-patts/soul-patts-2026-11-03T143550.png
security:
- kind: domain-security
  name: Soul Patts Domain Security
  slug: soul-patts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: soul-patts
tags:
- Company
- Investment
- Financial Services
- Australia
- ASX Listed
- Private Credit
- Real Assets
website: https://soulpatts.com.au/
---
