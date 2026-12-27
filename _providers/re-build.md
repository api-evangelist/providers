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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/re-build/security/re-build-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/re-build-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rebuildmanufacturing.com
- group: company
  title: ''
  type: Blog
  url: https://rebuildmanufacturing.com/newsroom/
- group: operate
  title: ''
  type: Support
  url: https://rebuildmanufacturing.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rebuildmanufacturing.com/legal/website-terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rebuildmanufacturing.com/legal/privacy-policy/
- group: other
  title: ''
  type: X
  url: https://x.com/ReBuildMFG
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/re-build-manufacturing
- group: commercial
  href: https://artifacts.apis.io/re-build/terms/re-build-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/re-build-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/re-build/privacy/re-build-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/re-build-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/re-build/eligibility/re-build-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/re-build-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/re-build/data-license/re-build-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/re-build-data-license.yml
created: '2026-07-17'
description: Re:Build Manufacturing is a U.S.-based industrial engineering and manufacturing company that takes complex products from concept to full-rate production through integrated design, engineering, and scalable domestic manufacturing. Founded to rebuild American manufacturing capacity, the company operates a family of specialized engineering and production businesses across more than 14 U.S. locations, spanning aerospace and defense, electrification, energy and environment, medical devices, and robotics and automation. With 400+ engineers and roughly one million square feet of industrial footprint, Re:Build partners with startups and established manufacturers to develop, industrialize, and produce advanced physical products. It was surfaced as a portfolio company of General Catalyst and added to the API Evangelist network; enrichment confirms it is an industrial/manufacturing company with no public API, developer, or machine surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/re-build.png
layout: provider
modified: '2026-07-20'
name: Re:Build
nav: Providers
network: true
overview: 'Re:Build is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Manufacturing, Industrial, and Engineering.


  Re:Build''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.24
  coverage:
    artifact_dirs: 9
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.2
  provenance: null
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
screenshot: https://apis.io/screenshots/re-build/re-build-2026-09-02T152942.png
security:
- kind: domain-security
  name: Re:Build Domain Security
  slug: re-build-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: re-build
tags:
- Company
- Enterprise
- Manufacturing
- Industrial
- Engineering
- Aerospace and Defense
- Robotics
website: https://www.rebuildmanufacturing.com
---
