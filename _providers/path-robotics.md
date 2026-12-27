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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/path-robotics/security/path-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/path-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.path-robotics.com
- group: company
  title: ''
  type: About
  url: https://www.path-robotics.com/about
- group: other
  title: ''
  type: Obsidian
  url: https://www.path-robotics.com/obsidian
- group: start
  title: ''
  type: Demo
  url: https://www.path-robotics.com/demo
- group: other
  title: ''
  type: Resources
  url: https://www.path-robotics.com/resources
- group: company
  title: ''
  type: News
  url: https://www.path-robotics.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.path-robotics.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.path-robotics.com/demo
- group: build
  title: ''
  type: GitHub
  url: https://github.com/path-robotics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/path-robotics
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/path-robotics
created: '2026-05-24'
description: Path Robotics is a Columbus, Ohio autonomous welding robotics company founded in 2018 by brothers Andy and Alex Lonsberry (CEO and CTO) out of Case Western Reserve University. The company builds AI-powered intelligent welding cells that automate metal fabrication for defense shipyards, utility and energy infrastructure, data centers, and heavy industry. Its core technology is Obsidian, a physical-AI reinforcement-learning agent trained inside Path's proprietary Weld World Model on tens of millions of welded inches; Obsidian runs at the edge of each cell and makes real-time, seam-by-seam welding decisions using a sensor stack of two cameras plus four lasers that deliver sub-millimeter 360-degree awareness around the torch. Path markets the cells with a CapEx-free consumption model and reports 97%+ first-pass yield, 4x productivity, and 30% lower welding costs across customers including HII (America's largest military shipbuilder), Saronic, LAD Services, Tycrop, Mine Rite Technologies,
  and Millerbernd. In April 2026 Path announced Rove, a mobile welding system mounted on a quadruped platform, extending its addressable geometry beyond fixed-cell applications. The company has raised approximately $271M across Seed through Series D from Drive Capital, Matter Venture Partners, Tiger Global, Addition, and Yamaha Motor Ventures, with the most recent $100M Series D closing in October 2024. Path Robotics has no public developer API, SDK, or webhook surface; its GitHub organization contains roughly 50 repositories that are almost entirely upstream open-source forks (ROS, protobuf, abseil, ceres-solver, pytorch3d, etc.) used as internal build dependencies rather than published developer artifacts. Revenue is earned through welding-cell deployments, services, and the consumable weld-output model — not API monetization.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/path-robotics.png
jsonld:
- class_count: 25
  name: Path Robotics Context
  property_count: 9
  slug: path-robotics-context
layout: provider
modified: '2026-05-24'
name: Path Robotics
nav: Providers
network: true
overview: 'Path Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Welding, Autonomous Welding, Industrial Robotics, and Manufacturing.


  The Path Robotics catalog on APIs.io includes 1 JSON-LD context.


  Path Robotics'' developer surface includes product news, GitHub presence, and 10 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 13.2
      score: 6.3
      weight: 0.15
    base: 9.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.47
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/path-robotics/path-robotics-2026-06-20T191442.png
security:
- kind: domain-security
  name: Path Robotics Domain Security
  slug: path-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: path-robotics
tags:
- Robotics
- Welding
- Autonomous Welding
- Industrial Robotics
- Manufacturing
- Physical AI
- Embodied AI
- Reinforcement Learning
- World Models
- Obsidian
- Weld World Model
- Computer Vision
- LiDAR
- Defense
- Shipbuilding
- Energy Infrastructure
- Data Center
- Heavy Industry
- Hardware
- Columbus Ohio
website: https://www.path-robotics.com
---
