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
- group: company
  title: ''
  type: Website
  url: https://oriient.me/
- group: company
  title: ''
  type: Blog
  url: https://www.oriient.me/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.oriient.me/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oriient.me/terms-and-conditions/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oriient
- group: build
  href: https://artifacts.apis.io/oriient/packages/oriient-packages.yml
  title: ''
  type: Packages
  url: packages/oriient-packages.yml
- group: build
  href: https://artifacts.apis.io/oriient/packages/oriient-packages.yml
  title: ''
  type: SDKs
  url: packages/oriient-packages.yml
- group: agent
  href: https://artifacts.apis.io/oriient/llms/oriient-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oriient-llms.txt
- group: auth
  href: https://artifacts.apis.io/oriient/security/oriient-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oriient-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/oriient/terms/oriient-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oriient-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oriient/eligibility/oriient-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oriient-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/oriient/data-license/oriient-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oriient-data-license.yml
created: '2026-07-17'
description: Oriient provides software-only, hardware-free indoor positioning ("indoor GPS") and navigation delivered as a SaaS SDK. Its geomagnetic technology reaches roughly 1-meter (3-foot) accuracy indoors without Wi-Fi, beacons, or installed infrastructure, powering product finding, order picking, visitor navigation, asset tracking, and in-store analytics for retail, grocery, and smart-building customers across thousands of locations. Oriient New Media Ltd is based in Tel Aviv and is a Techstars portfolio company. Oriient ships first-party mobile SDKs (including a React-Native Product Location AI package on npm) rather than a public REST API; integration is gated behind a customer dashboard and sales.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oriient.png
layout: provider
modified: '2026-07-20'
name: Oriient
nav: Providers
network: true
overview: 'Oriient is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Indoor Positioning, Indoor Navigation, Location Services, and Geolocation.


  Oriient''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 12.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.98
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oriient/oriient-2026-08-07T190941.png
security:
- kind: domain-security
  name: Oriient Domain Security
  slug: oriient-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oriient
tags:
- Company
- Indoor Positioning
- Indoor Navigation
- Location Services
- Geolocation
- SDK
- Retail
- Asset Tracking
website: https://oriient.me/
---
