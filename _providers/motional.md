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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/motional/plans/motional-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/motional-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/motional/rate-limits/motional-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/motional-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/motional/finops/motional-finops.yml
  title: ''
  type: FinOps
  url: finops/motional-finops.yml
- group: auth
  href: https://artifacts.apis.io/motional/security/motional-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/motional-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/motional/security/motional-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motional-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://motional.com
- group: company
  title: ''
  type: AboutUs
  url: https://motional.com/about
- group: company
  title: ''
  type: Newsroom
  url: https://motional.com/newsroom
- group: company
  title: ''
  type: News
  url: https://motional.com/news
- group: company
  title: ''
  type: Blog
  url: https://motional.com/news
- group: other
  title: ''
  type: TechnicallySpeaking
  url: https://motional.com/technicallyspeaking
- group: company
  title: ''
  type: PressKit
  url: https://motional.com/press-kit
- group: other
  title: ''
  type: Safety
  url: https://motional.com/safety
- group: other
  title: ''
  type: Technology
  url: https://motional.com/technology
- group: other
  title: ''
  type: Vehicles
  url: https://motional.com/vehicles
- group: other
  title: ''
  type: OpenDataset
  url: https://www.nuscenes.org
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nutonomy
- group: company
  title: ''
  type: Careers
  url: https://motional.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://motional.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/motional
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/motionaldrive
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@MotionalDrive
- group: other
  title: ''
  type: ProductPage
  url: https://github.com/nutonomy/AVCDL
created: '2026-05-23'
description: Motional is a Boston-headquartered autonomous-vehicle company formed as a joint venture between Hyundai Motor Group and Aptiv. Its core product is an all-electric IONIQ 5 robotaxi built on a Hyundai E-GMP platform with Motional's full Level 4 autonomous driving stack and a sensor suite including lidar, radar, and cameras. Motional operates commercial robotaxi service in Las Vegas in partnership with Uber, Uber Eats, and Lyft, with additional operations in Boston, Pittsburgh, Santa Monica, Singapore, and Seoul. The company's most influential developer artifact is nuScenes, the open large-scale multimodal autonomous-driving dataset originally released by nuTonomy (a Motional predecessor), now a de facto benchmark for 3D perception research. Motional also publishes the nuscenes-devkit Python library and AVCDL cybersecurity development lifecycle materials on GitHub. Motional does not publish a traditional public developer API; the developer surface is research-dataset access plus
  open-source devkits.
finops:
- has_sources: false
  method: generated
  name: Motional Finops
  primary_unit: ''
  service_category: API
  slug: motional-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/motional.png
layout: provider
modified: '2026-07-25'
name: Motional
nav: Providers
network: true
overview: 'Motional is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Autonomous Vehicles, Robotaxi, Self-Driving, Hyundai, and Aptiv.


  Motional''s developer surface includes product news, engineering blog, YouTube channel, and 20 more developer resources.'
plans:
- name: Motional Plans Pricing
  plan_count: 1
  slug: motional-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Motional Rate Limits
  slug: motional-rate-limits
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 8.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/motional/motional-2026-06-20T185823.png
security:
- kind: domain-security
  name: Motional Domain Security
  slug: motional-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Motional Vulnerability Disclosure
  slug: motional-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: motional
tags:
- Autonomous Vehicles
- Robotaxi
- Self-Driving
- Hyundai
- Aptiv
- Open Dataset
- NU Scenes
- LiDAR
website: https://motional.com
---
