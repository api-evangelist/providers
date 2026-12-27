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
  href: https://artifacts.apis.io/transurban/hosts/transurban-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transurban-hosts.yml
- group: other
  href: https://artifacts.apis.io/transurban/vendors/transurban-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transurban-vendors.yml
- group: auth
  href: https://artifacts.apis.io/transurban/security/transurban-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transurban-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.transurban.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.transurban.com/newsroom.html
- group: company
  title: ''
  type: Blog
  url: https://medium.com/transurban
- group: operate
  title: ''
  type: Support
  url: https://www.transurban.com/contact-us.html
- group: company
  title: ''
  type: About
  url: https://www.transurban.com/about-us.html
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.transurban.com/investor-centre.html
- group: company
  title: ''
  type: Careers
  url: https://careers.transurban.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/transurban
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/transurban
- group: learn
  title: ''
  type: YouTube
  url: https://youtube.com/user/transurbangroup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.transurban.com/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.transurban.com/privacy.html
- group: commercial
  href: https://artifacts.apis.io/transurban/terms/transurban-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/transurban-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/transurban/privacy/transurban-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/transurban-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/transurban/eligibility/transurban-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/transurban-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/transurban/data-license/transurban-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/transurban-data-license.yml
created: '2026-10-22'
description: Transurban is one of the world's largest toll-road operators, designing, building and operating urban toll roads in Melbourne, Sydney and Brisbane in Australia and in North America, and researching new vehicle and road technology. Its site links to the Linkt tolling brand (linkt.com.au) and Express Lanes (expresslanes.com). No public developer portal or API documentation was found on transurban.com as of 2026-10-22; the profile was added from the apidays Australia 2026 harvest.
image: https://www.transurban.com/content/dam/transurban/banners/banner_road_safety_incident_response_tint_1920x1000.jpg
layout: provider
modified: '2026-10-22'
name: Transurban
nav: Providers
network: true
overview: 'Transurban is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Toll Roads, Transportation, Infrastructure, and Mobility.


  Transurban''s developer surface includes engineering blog, support, YouTube channel, and 16 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.32
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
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
  previous_composite: 12.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Transurban Domain Security
  slug: transurban-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transurban
tags:
- Company
- Toll Roads
- Transportation
- Infrastructure
- Mobility
- Australia
- Motorways
website: https://www.transurban.com/
---
