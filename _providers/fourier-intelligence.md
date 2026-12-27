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
  type: Blog
  url: https://fftai.com/blog/
- group: auth
  href: https://artifacts.apis.io/fourier-intelligence/security/fourier-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fourier-intelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fftai.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FFTAI
- group: company
  title: ''
  type: Blog
  url: https://fftai.github.io/
- group: build
  href: https://artifacts.apis.io/fourier-intelligence/packages/fourier-intelligence-packages.yml
  title: ''
  type: Packages
  url: packages/fourier-intelligence-packages.yml
- group: build
  href: https://artifacts.apis.io/fourier-intelligence/packages/fourier-intelligence-packages.yml
  title: ''
  type: SDKs
  url: packages/fourier-intelligence-packages.yml
created: '2026-07-17'
description: 'Fourier (Fourier Intelligence, founded 2015 and headquartered in Shanghai, China) is a full-stack robotics company that develops core robot technology and finished robot products. It began in rehabilitation robotics — exoskeletons and upper/lower-limb rehab devices such as the ArmMotus and ExoMotus lines and the RehabHub intelligent rehabilitation ecosystem — and has expanded into general-purpose humanoid robots (the GRx series, including GR-1 and GR-2), smart actuators (FSA), and dexterous hands. Fourier publishes first-party developer SDKs for robot control through its FFTAI GitHub organization: the RoCS (Robot Control System / General Robotics OS) client libraries for Python and JavaScript/TypeScript, and the fourier-grx control stack for the GRx humanoid series. Fourier is backed by SoftBank Vision Fund. These are device/robot-control developer libraries rather than a hosted web API; the company publishes no public REST/OpenAPI surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fourier-intelligence.png
layout: provider
modified: '2026-10-06'
name: Fourier Intelligence
nav: Providers
network: true
overview: 'Fourier Intelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Robotics, Rehabilitation Robotics, and Humanoid Robots.


  Fourier Intelligence''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 7.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.62
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fourier-intelligence/fourier-intelligence-2026-07-25T215051.png
security:
- kind: domain-security
  name: Fourier Intelligence Domain Security
  slug: fourier-intelligence-domain-security
  summary_line: TLSv1.3
slug: fourier-intelligence
tags:
- Company
- Health Tech
- Robotics
- Rehabilitation Robotics
- Humanoid Robots
- Exoskeleton
- SDK
website: https://fftai.com
---
