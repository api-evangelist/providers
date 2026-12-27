---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://www.smart-data.com/software/byo-data-hosting/#pricing
  - https://demo.ndsmartdata.com/
  trial: false
  try_now: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.smart-data.com/
- group: other
  title: ''
  type: Company
  url: https://nationaldrones.com.au/
- group: other
  title: ''
  type: Product
  url: https://www.smart-data.com/software/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smart-data.com/software/byo-data-hosting/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.ndsmartdata.com/accounts/register/
- group: start
  title: ''
  type: Login
  url: https://app.ndsmartdata.com/accounts/login/
- group: start
  href: https://artifacts.apis.io/smart-data/sandbox/smart-data-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/smart-data-sandbox.yml
- group: start
  title: ''
  type: Demo
  url: https://demo.ndsmartdata.com/
- group: operate
  title: ''
  type: Support
  url: https://www.smart-data.com/contact/
- group: operate
  title: ''
  type: Contact
  url: https://www.smart-data.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.smart-data.com/insights/
- group: other
  title: ''
  type: CaseStudies
  url: https://www.smart-data.com/case-studies/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smart-data.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smart-data.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/smart-data/plans/smart-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smart-data-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smart-data/rate-limits/smart-data-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smart-data-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smart-data/finops/smart-data-finops.yml
  title: ''
  type: FinOps
  url: finops/smart-data-finops.yml
- group: design
  href: https://artifacts.apis.io/smart-data/lifecycle/smart-data-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/smart-data-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/smart-data/security/smart-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smart-data-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/smart-data/llms/smart-data-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smart-data-llms.txt
- group: commercial
  href: https://artifacts.apis.io/smart-data/terms/smart-data-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/smart-data-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/smart-data/privacy/smart-data-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/smart-data-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/smart-data/eligibility/smart-data-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/smart-data-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/smart-data/data-license/smart-data-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/smart-data-data-license.yml
coverage:
  checked: '2026-08-14'
  detail: SmartData is National Drones' end-user drone-data workspace and ships no developer surface at all - the 50-URL sitemap on www.smart-data.com has no /docs, /api or /developers page, api./docs./developer. subdomains do not resolve on either smart-data.com or ndsmartdata.com, and the only machine surface that exists is the Django REST backend the web app itself calls at app.ndsmartdata.com/api/v1/, which is undocumented and answers anonymous callers with 403 {"detail":"Authentication credentials were not provided."}.
  evidence:
  - status: 404
    url: https://www.smart-data.com/openapi.json
  - status: 404
    url: https://www.smart-data.com/docs/
  - status: 404
    url: https://www.smart-data.com/llms.txt
  - status: 404
    url: https://www.smart-data.com/.well-known/agent-card.json
  - status: 403
    url: https://app.ndsmartdata.com/api/v1/
  - status: 404
    url: https://app.ndsmartdata.com/api/v1/schema/
  - status: 404
    url: https://app.ndsmartdata.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-03-16'
description: 'SmartData is a hosted drone-data workspace built and operated by National Drones, a CASA ReOC holder and Registered Training Organisation headquartered at Level 34, 1 Eagle Street, Brisbane, Australia. Teams bring processed, viewer-ready outputs from DJI Terra, Agisoft Metashape or their own photogrammetry workflow into SmartData and share one secure browser workspace where clients and asset owners can inspect, measure, compare and sign off on the data instead of passing files around. The platform hosts orthomosaic views, Cesium 3D Tiles, tiled point clouds and Gaussian Splat packages, layers AI-assisted inspection review, measurements, change detection, reporting and role-based team governance over them, and is expanding into processing and analytics workflows for DJI L3 LiDAR, Elios confined-space data, powerline corridor analytics and forestry intelligence. It serves power and utilities, telecommunications, mining and resources, forestry and environment, and infrastructure
  and construction. SmartData is sold as an end-user SaaS product: it publishes pricing, a public demo sandbox and self-service signup, but no API, developer portal, SDK, webhook surface or machine-readable contract of any kind.'
finops:
- has_sources: true
  method: derived
  name: SmartData Finops
  primary_unit: hosted dataset
  service_category: SaaS
  slug: smart-data-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smart-data.png
layout: provider
modified: '2026-08-14'
name: SmartData
nav: Providers
network: true
overview: 'SmartData is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Drone Data, Geospatial, Asset Inspection, Photogrammetry, and LiDAR.


  SmartData''s developer surface includes pricing, signup flow, sandbox, support, engineering blog, and 19 more developer resources.'
plans:
- name: SmartData Plans Pricing
  plan_count: 4
  slug: smart-data-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: SmartData Rate Limits
  slug: smart-data-rate-limits
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 13.2
      score: 6.8
      weight: 0.15
    base: 23.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.84
  coverage:
    artifact_dirs: 15
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 22.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smart-data/smart-data-2026-06-20T194035.png
security:
- kind: domain-security
  name: SmartData Domain Security
  slug: smart-data-domain-security
  summary_line: TLSv1.3 · HSTS
slug: smart-data
tags:
- Drone Data
- Geospatial
- Asset Inspection
- Photogrammetry
- LiDAR
- Point Cloud
- 3D Visualization
- Gaussian Splatting
- Computer Vision
- Infrastructure
- Utilities
- Mining
- Forestry
- Australia
website: https://www.smart-data.com/
---
