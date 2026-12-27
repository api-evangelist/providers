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
- group: auth
  href: https://artifacts.apis.io/avea-robotics/security/avea-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avea-robotics-domain-security.yml
- group: company
  title: Website
  type: Website
  url: https://www.avearobotics.com
- group: docs
  title: Documentation
  type: Documentation
  url: https://docs.avearobotics.com
- group: company
  title: Blog
  type: Blog
  url: https://avearobotics.substack.com/
created: '2026-07-17'
description: Avea Robotics is a San Francisco-based robotics software company (Y Combinator Spring 2026) building teleoperation software that lets operators control robots from anywhere in the world with ultra-low latency. Its product, Sentinel, provides real-time remote control, immersive viewing, haptic feedback, and multi-stream video so operators can remotely intervene and keep robots running continuously. The platform supports industrial robotic arms, humanoid robots, and custom systems, and targets use cases such as data collection for Physical AI training, remote real-world robot deployment, and supervised autonomy with human oversight. Integration is handled during onboarding by sharing a robot's URDF and joint control API rather than through a public developer API. As an early-stage startup, Avea Robotics publishes a website, Notion-hosted documentation, and a Substack blog, but does not yet expose a public REST API, OpenAPI specification, SDKs, or a self-serve developer platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/avea-robotics.png
layout: provider
modified: '2026-07-18'
name: Avea Robotics
nav: Providers
network: true
overview: 'Avea Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Teleoperation, Robots, and Physical AI.


  Avea Robotics'' developer surface includes documentation, engineering blog, and 2 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.21
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avea-robotics/avea-robotics-2026-07-25T201915.png
security:
- kind: domain-security
  name: Avea Robotics Domain Security
  slug: avea-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: avea-robotics
tags:
- Company
- Robotics
- Teleoperation
- Robots
- Physical AI
- Remote Operation
- Automation
- Y Combinator
website: https://www.avearobotics.com
---
