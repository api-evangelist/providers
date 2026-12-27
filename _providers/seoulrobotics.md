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
  band: agent-aware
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
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Protocol Buffers contracts for Horus, Seoul Robotics' 3D LiDAR perception software, published in the open-source horus-sdk repository (C++ and Python SDKs). Services include DetectionService, Detectio
  name: Seoul Robotics Horus SDK RPC Services
  slug: horus-sdk
- description: Protocol Buffers message definitions for the output of SENSR, Seoul Robotics' LiDAR perception software (object, zone, point cloud and history messages), published in the seoulrobotics/sensr_proto rep
  name: Seoul Robotics SENSR Output Protocol Buffers
  slug: sensr-proto
- description: Protocol Buffers definitions used by the Seoul Robotics license server (license file format and error codes), published in the seoulrobotics/license-protobuf repository.
  name: Seoul Robotics License Server Protocol Buffers
  slug: license-protobuf
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/seoulrobotics/changelog/seoulrobotics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/seoulrobotics-changelog.yml
- group: design
  href: https://artifacts.apis.io/seoulrobotics/conventions/seoulrobotics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/seoulrobotics-conventions.yml
- group: design
  href: https://artifacts.apis.io/seoulrobotics/lifecycle/seoulrobotics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/seoulrobotics-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/seoulrobotics/errors/seoulrobotics-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/seoulrobotics-error-codes.yml
- group: build
  href: https://artifacts.apis.io/seoulrobotics/integrations/seoulrobotics-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/seoulrobotics-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/seoulrobotics/packages/seoulrobotics-packages.yml
  title: ''
  type: SDKs
  url: packages/seoulrobotics-packages.yml
- group: build
  href: https://artifacts.apis.io/seoulrobotics/packages/seoulrobotics-packages.yml
  title: ''
  type: Packages
  url: packages/seoulrobotics-packages.yml
- group: other
  href: https://artifacts.apis.io/seoulrobotics/hosts/seoulrobotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/seoulrobotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/seoulrobotics/vendors/seoulrobotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/seoulrobotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/seoulrobotics/security/seoulrobotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seoulrobotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seoulrobotics.org
- group: company
  title: ''
  type: Blog
  url: https://seoulrobotics.org/blog
- group: operate
  title: ''
  type: Support
  url: https://seoulrobotics.org/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seoulrobotics.org/privacy-policy-1
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seoulrobotics.org/terms-of-service-1
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/seoul-robotics/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/seoulrobotics
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCcfXs-yXfkN3VfhAwUTooFg
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seoulrobotics
created: '2026-12-21'
description: Seoul Robotics is a South Korean B2B autonomous driving technology company, founded in 2017, that builds 3D LiDAR perception software. Its Autonomy Through Infrastructure (ATI) approach and Level 5 Control Tower (LV5 CTRL TWR) put the autonomous driving system into the infrastructure to marshal non-autonomous vehicles in finished vehicle logistics and factories, and its perception software is also used for smart intersections and traffic safety.
image: https://static1.squarespace.com/static/64497cc5a1eda67135e1c952/t/644f7f040af479331d0bf2e1/1739929846581/SR-Logo-Signature.png?format=1500w
layout: provider
modified: '2026-12-24'
name: Seoul Robotics
nav: Providers
network: true
overview: 'Seoul Robotics is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous Driving, LiDAR, 3D Perception, and Robotics.


  Seoul Robotics'' developer surface includes changelog, engineering blog, support, YouTube channel, and 15 more developer resources.'
plans:
- name: Seoul Robotics Plans Pricing
  plan_count: 0
  slug: seoulrobotics-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Seoul Robotics Rate Limits
  slug: seoulrobotics-rate-limits
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 22.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.25
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 14.0
    discoverability: 62.5
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seoul Robotics Domain Security
  slug: seoulrobotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seoulrobotics
tags:
- Company
- Autonomous Driving
- LiDAR
- 3D Perception
- Robotics
- Smart Infrastructure
- Logistics
website: https://seoulrobotics.org
---
