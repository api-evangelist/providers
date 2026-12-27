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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.origami-robotics.com/blog/
- group: auth
  href: https://artifacts.apis.io/origami-robotics/security/origami-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/origami-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.origami-robotics.com
created: '2026-07-17'
description: Origami Robotics is a Y Combinator (Winter 2026) hardware startup based in Millbrae, California building advanced robotic hands designed specifically for machine learning and general-purpose robotic manipulation. The company designs a high-degrees-of-freedom hand with in-joint motors, co-designed with a matching data-collection glove that eliminates the embodiment gap between human and robot manipulation so that real-world training data transfers directly to deployed robots. Its focus areas include force transparency, avoiding the sim-to-real problems of high-ratio gearboxes, and scaling real-world manipulation data by deploying devices "in the wild." Origami Robotics targets industrial automation in manufacturing and logistics and has sold hands to Physical AI research labs including Amazon. Origami Robotics is a hardware and robotics company; as of this profile it publishes no public API, SDK, developer portal, or machine-readable interface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/origami-robotics.png
layout: provider
modified: '2026-10-06'
name: Origami Robotics
nav: Providers
network: true
overview: 'Origami Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Robotic Hands, Machine Learning, and Manipulation.


  Origami Robotics'' developer surface includes engineering blog and 2 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.33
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/origami-robotics/origami-robotics-2026-08-07T190926.png
security:
- kind: domain-security
  name: Origami Robotics Domain Security
  slug: origami-robotics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: origami-robotics
tags:
- Company
- Robotics
- Robotic Hands
- Machine Learning
- Manipulation
- Physical AI
- Hardware
- Automation
website: https://www.origami-robotics.com
---
