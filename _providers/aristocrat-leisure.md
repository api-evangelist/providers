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
    dynamic_client_registration: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/aristocrat-leisure/vendors/aristocrat-leisure-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aristocrat-leisure-vendors.yml
- group: agent
  href: https://artifacts.apis.io/aristocrat-leisure/well-known/aristocrat-leisure-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aristocrat-leisure-well-known.yml
- group: other
  href: https://artifacts.apis.io/aristocrat-leisure/hosts/aristocrat-leisure-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aristocrat-leisure-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.aristocrat.com/
- group: auth
  href: https://artifacts.apis.io/aristocrat-leisure/security/aristocrat-leisure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aristocrat-leisure-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aristocrat.com/
- group: company
  title: ''
  type: About
  url: https://www.aristocrat.com/about/
- group: company
  title: ''
  type: Newsroom
  url: https://www.aristocrat.com/news/
- group: operate
  title: ''
  type: Support
  url: https://www.aristocrat.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aristocrat.com/legal-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aristocrat.com/privacy-policy/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.aristocrat.com/
- group: company
  title: ''
  type: Careers
  url: https://careers.aristocrat.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aristocratcorporate
- group: commercial
  href: https://artifacts.apis.io/aristocrat-leisure/terms/aristocrat-leisure-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aristocrat-leisure-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aristocrat-leisure/privacy/aristocrat-leisure-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aristocrat-leisure-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aristocrat-leisure/eligibility/aristocrat-leisure-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aristocrat-leisure-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aristocrat-leisure/data-license/aristocrat-leisure-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aristocrat-leisure-data-license.yml
created: '2026-10-21'
description: 'Aristocrat Leisure Limited (ASX: ALL) describes itself as a global gaming content and technology company and mobile games publisher. Its corporate site at aristocrat.com covers its gaming business (Aristocrat Gaming) and mobile games (Pixel United), alongside news, investor relations and careers. No public developer portal, API documentation or API reference was found on its own site; portal.aristocrat.com is a sign-in portal, not developer documentation.'
image: https://s25652.pcdn.co/wp-content/uploads/2021/11/aristocrat-home.jpg.optimal.jpg
layout: provider
modified: '2026-10-21'
name: Aristocrat Leisure
nav: Providers
network: true
overview: 'Aristocrat Leisure is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Casino Gaming, Mobile Games, and Gaming Technology.


  Aristocrat Leisure''s developer surface includes support and 17 more developer resources.'
plans:
- name: Aristocrat Leisure Plans Pricing
  plan_count: 0
  slug: aristocrat-leisure-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Aristocrat Leisure Rate Limits
  slug: aristocrat-leisure-rate-limits
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.78
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 14.0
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
  previous_composite: 13.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aristocrat-leisure/aristocrat-leisure-2026-11-03T121122.png
security:
- kind: domain-security
  name: Aristocrat Leisure Domain Security
  slug: aristocrat-leisure-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aristocrat-leisure
tags:
- Company
- Gaming
- Casino Gaming
- Mobile Games
- Gaming Technology
- Entertainment
- Australia
website: https://www.aristocrat.com/
---
