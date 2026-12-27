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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.apex.ai/blog-feed.xml
- group: auth
  href: https://artifacts.apis.io/apex-ai/security/apex-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apex-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.apex.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ApexAI
- group: company
  title: ''
  type: Blog
  url: https://www.apex.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apex.ai/privacy
- group: other
  href: https://artifacts.apis.io/apex-ai/privacy/apex-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apex-ai-privacy-policy.yml
created: '2026-07-17'
description: Apex.AI is an embedded and autonomous software company whose tagline is "software that moves," focused on safe, real-time, software-defined systems (SDx) for automotive, robotics, and other safety-critical embedded platforms. Its product line includes Apex.Grace (deterministic embedded execution framework, an automotive-grade evolution of ROS 2), Apex.Ida (high-speed fault-tolerant middleware for sensor, compute, and cloud connectivity), Apex.OS for V&V (data recording and replay for validating autonomous systems), and Apex.Alan (automated tooling and CI/CD workflows for safe software development at scale). Apex.AI also provides technical assessment, architecture, embedded and cloud software development, CI/CD pipeline, and ROS 1 to ROS 2 migration services. The company is a maintainer of substantial ROS 2 and embedded middleware open source. It is backed by Canaan Partners and Lightspeed Venture Partners. This profile was enriched by the API Evangelist pipeline; Apex.AI publishes
  no public developer REST API at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apex-ai.png
layout: provider
modified: '2026-10-06'
name: Apex.AI
nav: Providers
network: true
overview: 'Apex.AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Embedded, Autonomous Vehicles, Robotics, and Middleware.


  Apex.AI''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.97
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apex-ai/apex-ai-2026-07-25T200559.png
security:
- kind: domain-security
  name: Apex.AI Domain Security
  slug: apex-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apex-ai
tags:
- Company
- Embedded
- Autonomous Vehicles
- Robotics
- Middleware
- Software Defined Vehicle
- ROS 2
- Automotive
- Safety Critical
website: https://www.apex.ai/
---
