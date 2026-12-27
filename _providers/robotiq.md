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
  url: https://robotiq.com
- group: docs
  title: ''
  type: Documentation
  url: https://blog.robotiq.com/knowledge
- group: operate
  title: ''
  type: Support
  url: https://robotiq.com/support
- group: company
  title: ''
  type: Blog
  url: https://blog.robotiq.com
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.robotiq.com/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/robotiq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://robotiq.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/robotiq/packages/robotiq-packages.yml
  title: ''
  type: Packages
  url: packages/robotiq-packages.yml
- group: build
  href: https://artifacts.apis.io/robotiq/packages/robotiq-packages.yml
  title: ''
  type: SDKs
  url: packages/robotiq-packages.yml
- group: auth
  href: https://artifacts.apis.io/robotiq/security/robotiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robotiq-domain-security.yml
- group: other
  href: https://artifacts.apis.io/robotiq/privacy/robotiq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/robotiq-privacy-policy.yml
created: '2026-07-17'
description: Robotiq designs and manufactures collaborative robotics hardware and software — adaptive grippers, vacuum grippers, force-torque sensors, wrist cameras, and pre-engineered workcells for palletizing, machine tending, screwdriving, and assembly. Founded in 2008 and headquartered in Lévis, Quebec, Canada, the company helps manufacturers automate repetitive tasks by embedding task intelligence ("Intelligence Made Physical") directly into end-of-arm tooling for platforms such as Universal Robots, FANUC CRX, and Omron/Techman. Robotiq publishes open-source ROS drivers and a C++ gripper SDK through its GitHub organization, but it does not operate a public web/REST API — this profile captures its developer-facing identity, open-source SDKs, and domain security posture rather than a hosted API surface.
image: https://robotiq.com/hubfs/favicon-32x32-1e60fbc9121451d8bf09f1a45967594c.png
layout: provider
modified: '2026-07-21'
name: Robotiq
nav: Providers
network: true
overview: 'Robotiq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Automation, Manufacturing, and Collaborative Robots.


  Robotiq''s developer surface includes documentation, support, engineering blog, and 8 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 12.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.61
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/robotiq/robotiq-2026-09-02T154014.png
security:
- kind: domain-security
  name: Robotiq Domain Security
  slug: robotiq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: robotiq
tags:
- Company
- Robotics
- Automation
- Manufacturing
- Collaborative Robots
- Grippers
- End-of-Arm Tooling
- Palletizing
- Machine Tending
- Sensors
- Hardware
website: https://robotiq.com
---
