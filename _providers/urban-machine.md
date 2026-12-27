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
  href: https://artifacts.apis.io/urban-machine/security/urban-machine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urban-machine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://urbanmachine.build
- group: company
  title: ''
  type: Blog
  url: https://urbanmachine.build/updates
- group: operate
  title: ''
  type: Support
  url: https://urbanmachine.build/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UrbanMachine
- group: build
  href: https://artifacts.apis.io/urban-machine/packages/urban-machine-packages.yml
  title: ''
  type: Packages
  url: packages/urban-machine-packages.yml
- group: agent
  href: https://artifacts.apis.io/urban-machine/well-known/urban-machine-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/urban-machine-well-known.yml
- group: agent
  href: https://artifacts.apis.io/urban-machine/llms/urban-machine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/urban-machine-llms.txt
created: '2026-07-17'
description: Urban Machine is a GV-backed robotics company building AI and computer-vision powered machines that remove metal fasteners (nails, staples, and screws) from construction and demolition lumber waste, reclaiming it for premium wood products and circular-economy reuse. The company publishes no public API, but maintains an open-source ROS/Python robotics tooling footprint on GitHub, including the colcon-poetry-ros package on PyPI.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/urban-machine.png
layout: provider
modified: '2026-07-21'
name: Urban Machine
nav: Providers
network: true
overview: 'Urban Machine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Robotics, Construction, and Wood Reclamation.


  Urban Machine''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.45
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/urban-machine/urban-machine-2026-09-02T165149.png
security:
- kind: domain-security
  name: Urban Machine Domain Security
  slug: urban-machine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: urban-machine
tags:
- Company
- Artificial Intelligence
- Robotics
- Construction
- Wood Reclamation
- Circular Economy
- Computer Vision
website: https://urbanmachine.build
---
