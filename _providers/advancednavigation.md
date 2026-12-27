---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HTTP/JSON API for Advanced Navigation's Kinematica cloud GNSS/INS post-processing kinematic (PPK) service. Eleven documented calls let a customer application create a data set, upload primary and seco
  name: Kinematica API
  slug: advancednavigation-kinematica
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/advancednavigation/security/advancednavigation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advancednavigation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.advancednavigation.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.advancednavigation.com/documentation/
- group: docs
  title: ''
  type: Documentation
  url: https://www.advancednavigation.com/documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://www.advancednavigation.com/accessories/gnss-ins-post-processing/kinematica/api-reference-manual/
- group: operate
  title: ''
  type: Support
  url: https://help.advancednavigation.com/s/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.advancednavigation.com/
- group: company
  title: ''
  type: Blog
  url: https://www.advancednavigation.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/advanced-navigation
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.advancednavigation.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.advancednavigation.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://hq.advancednavigation.com.au/kinematica/home.jsp
- group: start
  title: ''
  type: SignUp
  url: https://hq.advancednavigation.com.au/kinematica/home.jsp
- group: build
  href: https://artifacts.apis.io/advancednavigation/packages/advancednavigation-packages.yml
  title: ''
  type: Packages
  url: packages/advancednavigation-packages.yml
- group: build
  href: https://artifacts.apis.io/advancednavigation/packages/advancednavigation-packages.yml
  title: ''
  type: SDKs
  url: packages/advancednavigation-packages.yml
- group: auth
  href: https://artifacts.apis.io/advancednavigation/authentication/advancednavigation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/advancednavigation-authentication.yml
- group: operate
  href: https://artifacts.apis.io/advancednavigation/rate-limits/advancednavigation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/advancednavigation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/advancednavigation/plans/advancednavigation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/advancednavigation-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/advancednavigation/errors/advancednavigation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/advancednavigation-problem-types.yml
- group: design
  href: https://artifacts.apis.io/advancednavigation/lifecycle/advancednavigation-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/advancednavigation-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/advancednavigation/lifecycle/advancednavigation-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/advancednavigation-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/advancednavigation/conventions/advancednavigation-conventions.yml
  title: ''
  type: Conventions
  url: conventions/advancednavigation-conventions.yml
- group: operate
  href: https://artifacts.apis.io/advancednavigation/changelog/advancednavigation-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/advancednavigation-changelog.yml
- group: design
  href: https://artifacts.apis.io/advancednavigation/data-model/advancednavigation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/advancednavigation-data-model.yml
- group: design
  href: https://artifacts.apis.io/advancednavigation/conformance/advancednavigation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/advancednavigation-conformance.yml
- group: agent
  href: https://artifacts.apis.io/advancednavigation/llms/advancednavigation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/advancednavigation-llms.txt
- group: commercial
  href: https://artifacts.apis.io/advancednavigation/terms/advancednavigation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/advancednavigation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/advancednavigation/privacy/advancednavigation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/advancednavigation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/advancednavigation/eligibility/advancednavigation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/advancednavigation-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/advancednavigation/data-license/advancednavigation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/advancednavigation-data-license.yml
created: '2026-09-09'
description: Advanced Navigation is an Australian navigation and robotics manufacturer (Sydney, NSW) building inertial navigation systems (INS), IMU/AHRS, GNSS compasses, acoustic/USBL subsea positioning and underwater robotics for air, land, sea and space — the Boreas FOG and Certus MEMS GNSS/INS families, Motus, GNSS Compass, Subsonus USBL, Subsonus Tag and the Hydrus micro-AUV, plus the Chimera laser velocity sensor and Air Data Unit aiding accessories. Its devices speak the proprietary binary Advanced Navigation Packet Protocol (ANPP), documented in per-product reference manuals and implemented by first-party C SDKs, a Python SDK on PyPI and ROS 1 / ROS 2 drivers. Its one public web API is the Kinematica API — an HTTP/JSON interface to the Kinematica cloud GNSS/INS post-processing (PPK) service, documented as a versioned PDF reference manual rather than a machine-readable specification.
finops:
- has_sources: true
  method: derived
  name: Advanced Navigation Finops
  primary_unit: minute of data processed
  service_category: ''
  slug: advancednavigation-finops
  template: false
image: https://www.advancednavigation.com/wp-content/uploads/2024/08/adnav_logo_420x91-colour.webp
layout: provider
modified: '2026-09-09'
name: Advanced Navigation
nav: Providers
network: true
overview: 'Advanced Navigation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Navigation, Inertial Navigation, GNSS, and Positioning.


  Advanced Navigation''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 23 more developer resources.'
plans:
- name: Advanced Navigation Plans Pricing
  plan_count: 3
  slug: advancednavigation-plans-pricing
- name: Advanced Navigation Price Estimates
  plan_count: 0
  slug: advancednavigation-price-estimates
random_paper: 14
rate_limits:
- limit_count: 1
  name: Advanced Navigation Rate Limits
  slug: advancednavigation-rate-limits
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 41.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.03
  coverage:
    artifact_dirs: 27
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 42.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/advancednavigation/advancednavigation-2026-10-11T092854.png
security:
- kind: authentication
  name: Advanced Navigation Authentication
  slug: advancednavigation-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Advanced Navigation Domain Security
  slug: advancednavigation-domain-security
  summary_line: TLSv1.3 · DMARC
slug: advancednavigation
tags:
- Company
- Navigation
- Inertial Navigation
- GNSS
- Positioning
- Robotics
- Defense
- Subsea
- Geospatial
- Post-Processing
- Hardware
website: https://www.advancednavigation.com/
---
