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
  href: https://artifacts.apis.io/new-hope/hosts/new-hope-hosts.yml
  title: ''
  type: Hosts
  url: hosts/new-hope-hosts.yml
- group: auth
  href: https://artifacts.apis.io/new-hope/security/new-hope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/new-hope-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://newhopegroup.com.au/
- group: company
  title: ''
  type: About
  url: https://newhopegroup.com.au/about/
- group: company
  title: ''
  type: Newsroom
  url: https://newhopegroup.com.au/news/
- group: company
  title: ''
  type: Investors
  url: https://newhopegroup.com.au/investors/
- group: company
  title: ''
  type: Careers
  url: https://newhopegroup.com.au/careers/
- group: operate
  title: ''
  type: Support
  url: https://newhopegroup.com.au/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://newhopegroup.com.au/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newhopegroup.com.au/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/new-hope-coal/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/NewHopeGroupAustralia
- group: commercial
  href: https://artifacts.apis.io/new-hope/terms/new-hope-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/new-hope-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/new-hope/privacy/new-hope-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/new-hope-privacy-policy.yml
created: '2026-10-22'
description: New Hope Group (New Hope Corporation, ASX-listed) is an Australian coal producer with associated port and agricultural operations. It operates the Bengalla Mine in New South Wales (a joint venture with Taipower) and the New Acland Mine in southeast Queensland, plus Queensland Bulk Handling, with coal primarily exported to customers in Asia. No public developer API, documentation or developer portal was found on its website (newhopegroup.com.au).
image: https://newhopegroup.com.au/wp-content/uploads/mp/files/pages/images/newhope20230824-7rv0301-starlightmedia-1.jpg
layout: provider
modified: '2026-10-22'
name: New Hope Group
nav: Providers
network: true
overview: 'New Hope Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coal Mining, Energy, Agriculture, and Australia.


  New Hope Group''s developer surface includes support, YouTube channel, and 12 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 11.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.14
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
  previous_composite: 10.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/new-hope/new-hope-2026-11-03T140147.png
security:
- kind: domain-security
  name: New Hope Group Domain Security
  slug: new-hope-domain-security
  summary_line: TLSv1.3 · DMARC
slug: new-hope
tags:
- Company
- Coal Mining
- Energy
- Agriculture
- Australia
- ASX Listed
- Resources
website: https://newhopegroup.com.au/
---
