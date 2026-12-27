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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/charter-hall/well-known/charter-hall-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/charter-hall-well-known.yml
- group: other
  href: https://artifacts.apis.io/charter-hall/hosts/charter-hall-hosts.yml
  title: ''
  type: Hosts
  url: hosts/charter-hall-hosts.yml
- group: other
  href: https://artifacts.apis.io/charter-hall/vendors/charter-hall-vendors.yml
  title: ''
  type: Vendors
  url: vendors/charter-hall-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.charterhall.com.au/News/news-article/2026/09/21/chifley-north--a-circular-fitout-in-practice
- group: auth
  href: https://artifacts.apis.io/charter-hall/security/charter-hall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/charter-hall-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.charterhall.com.au/
- group: company
  title: ''
  type: About
  url: https://www.charterhall.com.au/why-charter-hall/people-and-values/About-Us
- group: start
  title: ''
  type: Login
  url: https://portal.charterhall.com.au/
- group: operate
  title: ''
  type: Support
  url: https://www.charterhall.com.au/Contact-Us
- group: operate
  title: ''
  type: FAQ
  url: https://www.charterhall.com.au/frequently-asked-questions
- group: company
  title: ''
  type: Blog
  url: https://www.charterhall.com.au/media-centre/news-and-insights/View-all-News
- group: other
  title: ''
  type: Leadership
  url: https://www.charterhall.com.au/why-charter-hall/leadership
- group: company
  title: ''
  type: Careers
  url: https://www.charterhall.com.au/why-charter-hall/people-and-values/work-with-us
- group: other
  title: ''
  type: Governance
  url: https://www.charterhall.com.au/corp-governance
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.charterhall.com.au/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.charterhall.com.au/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/charter-hall
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UChb4XB4nYcN18j4RmMfyUjQ
- group: commercial
  href: https://artifacts.apis.io/charter-hall/terms/charter-hall-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/charter-hall-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/charter-hall/privacy/charter-hall-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/charter-hall-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/charter-hall/eligibility/charter-hall-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/charter-hall-eligibility.yml
created: '2026-10-21'
description: 'Charter Hall (Charter Hall Group, ASX:CHC) describes itself as Australia''s leading diversified property funds manager, with more than $94 billion in funds under management after 35 years of investing in, managing and developing office, industrial and logistics, retail and social infrastructure property. It manages listed REITs (Charter Hall Retail REIT, Long WALE REIT, Social Infrastructure REIT), unlisted direct and wholesale property funds, and runs an online Investor Portal for applications and investor access. No public developer API, API documentation or developer portal was found on its own sites. Surfaced via the API Evangelist harvest backlog (source: australia-apidays-2026).'
image: https://www.charterhall.com.au/images/librariesprovider2/property-images/hero/office-hero/1-lonsdale-street/wesley-place.jpg
layout: provider
modified: '2026-10-21'
name: Charter Hall
nav: Providers
network: true
overview: 'Charter Hall is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Property Funds Management, REIT, and Investment Management.


  Charter Hall''s developer surface includes support, FAQ, engineering blog, YouTube channel, and 17 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 14.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.42
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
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
  previous_composite: 14.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/charter-hall/charter-hall-2026-11-03T123910.png
security:
- kind: domain-security
  name: Charter Hall Domain Security
  slug: charter-hall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: charter-hall
tags:
- Company
- Real Estate
- Property Funds Management
- REIT
- Investment Management
- Commercial Property
- Australia
website: https://www.charterhall.com.au/
---
