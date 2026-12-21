---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: The Spot SDK is an open-source SDK for developing applications and payloads for the Spot quadruped robot. Built on gRPC and Protocol Buffers, it provides Python and C++ libraries to control Spot, read
  name: Boston Dynamics Spot SDK
  slug: spot-sdk
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/boston-dynamics/plans/boston-dynamics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boston-dynamics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/boston-dynamics/rate-limits/boston-dynamics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/boston-dynamics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/boston-dynamics/finops/boston-dynamics-finops.yml
  title: ''
  type: FinOps
  url: finops/boston-dynamics-finops.yml
- group: auth
  href: https://artifacts.apis.io/boston-dynamics/security/boston-dynamics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/boston-dynamics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/boston-dynamics/security/boston-dynamics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boston-dynamics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bostondynamics.com/
- group: other
  title: ''
  type: Products
  url: https://bostondynamics.com/products/
- group: other
  title: ''
  type: SpotProductPage
  url: https://bostondynamics.com/products/spot/
- group: other
  title: ''
  type: AtlasProductPage
  url: https://bostondynamics.com/products/atlas/
- group: other
  title: ''
  type: StretchProductPage
  url: https://bostondynamics.com/products/stretch/
- group: other
  title: ''
  type: OrbitProductPage
  url: https://bostondynamics.com/products/orbit/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.bostondynamics.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/boston-dynamics
- group: operate
  title: ''
  type: Support
  url: https://support.bostondynamics.com/s/
- group: learn
  title: ''
  type: Training
  url: https://support.bostondynamics.com/s/bdu
- group: company
  title: ''
  type: Blog
  url: https://bostondynamics.com/blog/
- group: company
  title: ''
  type: News
  url: https://bostondynamics.com/news/
- group: other
  title: ''
  type: CaseStudies
  url: https://bostondynamics.com/case-studies/
- group: learn
  title: ''
  type: Videos
  url: https://bostondynamics.com/videos/
- group: company
  title: ''
  type: Partners
  url: https://bostondynamics.com/partners/
- group: operate
  title: ''
  type: ContactSales
  url: https://bostondynamics.com/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/boston-dynamics/
created: '2026-05-23'
description: Boston Dynamics, a Hyundai Motor Group subsidiary, designs advanced mobile robots including Spot (agile quadruped for dynamic sensing and industrial inspection), Atlas (electric humanoid for manufacturing), Stretch (warehouse case-handling robot), and the Orbit enterprise fleet management platform. Boston Dynamics publishes a public, open-source Spot SDK (Python and C++) on GitHub built on gRPC and Protocol Buffers for developing applications and payloads for Spot; Atlas and Stretch are enterprise products without public APIs.
finops:
- has_sources: false
  method: generated
  name: Boston Dynamics Finops
  primary_unit: ''
  service_category: API
  slug: boston-dynamics-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/boston-dynamics.png
jsonld:
- class_count: 25
  name: Boston Dynamics Context
  property_count: 13
  slug: boston-dynamics-context
layout: provider
modified: '2026-05-23'
name: Boston Dynamics
nav: Providers
network: true
overview: 'Boston Dynamics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Atlas, Boston Dynamics, Fleet Management, gRPC, and Hardware.


  The Boston Dynamics catalog on APIs.io includes 1 JSON-LD context.


  Boston Dynamics'' developer surface includes support, training material, engineering blog, product news, and 18 more developer resources.'
plans:
- name: Boston Dynamics Plans Pricing
  plan_count: 1
  slug: boston-dynamics-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Boston Dynamics Rate Limits
  slug: boston-dynamics-rate-limits
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    base: 21.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.47
  coverage:
    artifact_dirs: 10
    catalog_earned: 47.0
    catalog_earned_first_party: 0.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 37.2
    discoverability: 58.9
    operational_transparency: 19.0
  previous_composite: 21.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boston-dynamics/boston-dynamics-2026-06-20T173614.png
security:
- kind: domain-security
  name: Boston Dynamics Domain Security
  slug: boston-dynamics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Boston Dynamics Vulnerability Disclosure
  slug: boston-dynamics-vulnerability-disclosure
  summary_line: no policy recorded
slug: boston-dynamics
tags:
- Atlas
- Boston Dynamics
- Fleet Management
- gRPC
- Hardware
- Humanoid Robots
- Industrial Inspection
- Quadrupedal Robots
- Robotics
- Spot
- Stretch
- Warehouse Automation
website: https://bostondynamics.com/
---
