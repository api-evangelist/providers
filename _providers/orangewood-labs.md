---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Network interface of the OWL 6.5 robot controller: a gRPC server on port 18861 that commands robot motion (joint and Cartesian moves, FK/IK, teach mode, speed) plus TCP sockets on port 30001 (robot st'
  name: OWL Robot Client API
  slug: owl-robot-client-api
artifact_total: 4
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orangewood.co/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orangewood.co/privacy-policy/
- group: start
  href: https://artifacts.apis.io/orangewood-labs/sandbox/orangewood-labs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/orangewood-labs-sandbox.yml
- group: other
  href: https://artifacts.apis.io/orangewood-labs/hosts/orangewood-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/orangewood-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/orangewood-labs/integrations/orangewood-labs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/orangewood-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/orangewood-labs/vendors/orangewood-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/orangewood-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/orangewood-labs/packages/orangewood-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/orangewood-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/orangewood-labs/packages/orangewood-labs-packages.yml
  title: ''
  type: Packages
  url: packages/orangewood-labs-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.orangewood.co/
- group: auth
  href: https://artifacts.apis.io/orangewood-labs/security/orangewood-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orangewood-labs-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.orangewood.co/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orangewood-co
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orangewood-labs
- group: operate
  title: ''
  type: Support
  url: https://robogpt.orangewood.co/contact-us
created: '2026-12-23'
description: Orangewood Labs builds AI-powered collaborative robotic arms (the OWL 6.5) that are simple to operate, safe and affordable for manufacturing tasks such as bin picking, visual inspection, powder coating, bartending and spray painting, plus RoboGPT, a framework for programming a robot arm through voice or text commands. Developers control the OWL robot through a Python client over a gRPC server and TCP state sockets on the robot's local network, and through the owl-robot-sdk Python package against a ROS Noetic / Gazebo / MoveIt simulation stack.
image: https://www.orangewood.co/logo-white.png
layout: provider
modified: '2026-12-23'
name: Orangewood Labs
nav: Providers
network: true
overview: 'Orangewood Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Manufacturing, Artificial Intelligence, Collaborative Robots, and Robotics SDK.


  Orangewood Labs'' developer surface includes sandbox, documentation, support, and 11 more developer resources.'
plans:
- name: Orangewood Labs Plans Pricing
  plan_count: 0
  slug: orangewood-labs-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Orangewood Labs Rate Limits
  slug: orangewood-labs-rate-limits
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 16.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.3
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orangewood Labs Domain Security
  slug: orangewood-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: orangewood-labs
tags:
- Robotics
- Manufacturing
- Artificial Intelligence
- Collaborative Robots
- Robotics SDK
- Python
- gRPC
- ROS
- Simulation
website: https://www.orangewood.co/
---
