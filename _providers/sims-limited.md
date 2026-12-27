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
  href: https://artifacts.apis.io/sims-limited/hosts/sims-limited-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sims-limited-hosts.yml
- group: other
  href: https://artifacts.apis.io/sims-limited/vendors/sims-limited-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sims-limited-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.simsltd.com/leadership/
- group: auth
  href: https://artifacts.apis.io/sims-limited/security/sims-limited-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sims-limited-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.simsltd.com/
- group: company
  title: ''
  type: About
  url: https://www.simsltd.com/about/
- group: operate
  title: ''
  type: Support
  url: https://www.simsltd.com/contact/
- group: company
  title: ''
  type: Newsroom
  url: https://www.simsltd.com/news/
- group: company
  title: ''
  type: Investors
  url: https://www.simsltd.com/asx-filings/
- group: company
  title: ''
  type: Careers
  url: https://careers.simsltd.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.simsltd.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.simsltd.com/terms-of-use/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simslimited/
- group: commercial
  href: https://artifacts.apis.io/sims-limited/terms/sims-limited-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sims-limited-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sims-limited/privacy/sims-limited-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sims-limited-privacy-policy.yml
created: '2026-10-22'
description: Sims Limited is an ASX-listed global recycling company whose story began in 1917 with a single scrap metal yard in Sydney, Australia. The parent company took the name Sims Limited in 2020 to reflect the breadth of its businesses, including Sims Metal and Sims Lifecycle Services, which extend the life of discarded goods through advanced recycling and repurposing. Its stated purpose is to 'create a world without waste to preserve our planet'. Surfaced via the API Evangelist harvest backlog (australia-apidays-2026); its corporate site publishes no developer portal, API documentation or public API.
image: https://www.simsltd.com/wp-content/uploads/sites/18/2025/04/home-hero.jpg
layout: provider
modified: '2026-10-22'
name: Sims Limited
nav: Providers
network: true
overview: 'Sims Limited is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recycling, Metal Recycling, Circular Economy, and Sustainability.


  Sims Limited''s developer surface includes support and 14 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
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
  previous_composite: 10.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sims-limited/sims-limited-2026-11-03T143231.png
security:
- kind: domain-security
  name: Sims Limited Domain Security
  slug: sims-limited-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sims-limited
tags:
- Company
- Recycling
- Metal Recycling
- Circular Economy
- Sustainability
- Australia
- ASX Listed
website: https://www.simsltd.com/
---
