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
    cli: half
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/robocurve/security/robocurve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robocurve-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://robocurve.org
- group: docs
  title: ''
  type: Documentation
  url: https://inspectrobots.org
- group: docs
  title: ''
  type: APIReference
  url: https://inspectrobots.org/api/
- group: start
  title: ''
  type: Quickstart
  url: https://inspectrobots.org/guide/quickstart/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/robocurve
- group: operate
  title: ''
  type: Support
  url: https://github.com/robocurve/inspect-robots/issues
- group: build
  href: https://artifacts.apis.io/robocurve/packages/robocurve-packages.yml
  title: ''
  type: Packages
  url: packages/robocurve-packages.yml
- group: build
  href: https://artifacts.apis.io/robocurve/packages/robocurve-packages.yml
  title: ''
  type: SDKs
  url: packages/robocurve-packages.yml
- group: build
  href: https://artifacts.apis.io/robocurve/cli/robocurve-cli.yml
  title: ''
  type: CLI
  url: cli/robocurve-cli.yml
- group: agent
  href: https://artifacts.apis.io/robocurve/llms/robocurve-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/robocurve-llms.txt
- group: operate
  href: https://artifacts.apis.io/robocurve/changelog/robocurve-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/robocurve-changelog.yml
- group: agent
  href: https://artifacts.apis.io/robocurve/well-known/robocurve-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/robocurve-well-known.yml
created: '2026-07-17'
description: Robocurve is a San Francisco Public Benefit Corporation (Y Combinator Summer 2026) building open-source tools and independent benchmarks to help society understand what AI and robots can actually do in the physical world. Its flagship framework, Inspect Robots ("the Inspect AI for robotics"), runs any vision-language-action policy on any embodiment against any benchmark with full trace logs and live Rerun visualization, and integrates with ROS, Isaac Lab, and LeRobot. World Evals is its curated catalog of physical-world benchmarks (KitchenBench, DataCenterBench). Everything ships MIT-licensed as Python packages with a command-line interface rather than a hosted REST API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/robocurve.png
layout: provider
modified: '2026-07-21'
name: Robocurve
nav: Providers
network: true
overview: 'Robocurve is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Physical AI, Evaluation, and Benchmarks.


  Robocurve''s developer surface includes documentation, API reference, quickstart, support, CLI, changelog, and 7 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 12.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.39
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/robocurve/robocurve-2026-09-02T154008.png
security:
- kind: domain-security
  name: Robocurve Domain Security
  slug: robocurve-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: robocurve
tags:
- Company
- Robotics
- Physical AI
- Evaluation
- Benchmarks
- Open Source
- Machine Learning
- Vision Language Action
website: https://robocurve.org
---
