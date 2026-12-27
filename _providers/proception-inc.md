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
  score: 5.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Device SDK for the Proception Hand, Proception Glove and ProWristCam. Client libraries (C++, Python, Rust reference client, Android) connect to the local headless IPC host driver over ZeroMQ using a c
  name: Proception SDK
  slug: proception-sdk
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/proception-inc/cli/proception-inc-cli.yml
  title: ''
  type: CLI
  url: cli/proception-inc-cli.yml
- group: operate
  href: https://artifacts.apis.io/proception-inc/changelog/proception-inc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/proception-inc-changelog.yml
- group: auth
  href: https://artifacts.apis.io/proception-inc/security/proception-inc-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/proception-inc-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/proception-inc/lifecycle/proception-inc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/proception-inc-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/proception-inc/well-known/proception-inc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proception-inc-security.txt
- group: auth
  href: https://artifacts.apis.io/proception-inc/well-known/proception-inc-proception-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proception-inc-proception-security.txt
- group: agent
  href: https://artifacts.apis.io/proception-inc/well-known/proception-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proception-inc-well-known.yml
- group: other
  href: https://artifacts.apis.io/proception-inc/hosts/proception-inc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/proception-inc-hosts.yml
- group: build
  href: https://artifacts.apis.io/proception-inc/integrations/proception-inc-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/proception-inc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/proception-inc/vendors/proception-inc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/proception-inc-vendors.yml
- group: build
  href: https://artifacts.apis.io/proception-inc/packages/proception-inc-packages.yml
  title: ''
  type: Packages
  url: packages/proception-inc-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.proception.ai/dev/sdk
- group: start
  title: ''
  type: GettingStarted
  url: https://www.proception.ai/dev/docs/simulation/engines/mujoco-gen2
- group: auth
  href: https://artifacts.apis.io/proception-inc/security/proception-inc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/proception-inc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/proception-inc/security/proception-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proception-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.proception.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.proception.ai/dev
- group: docs
  title: ''
  type: Documentation
  url: https://www.proception.ai/dev/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Proception-AI
- group: operate
  title: ''
  type: Roadmap
  url: https://www.proception.ai/roadmap
- group: company
  title: ''
  type: Newsroom
  url: https://www.proception.ai/news
- group: operate
  title: ''
  type: Support
  url: https://www.proception.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.proception.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proception.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/proceptionai/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ProceptionAI
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ProceptionAI
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.proception.ai/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.proception.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.proception.ai/privacy
created: '2026-12-23'
description: 'Proception, Inc. is a Mountain View, California robotics company (Y Combinator-backed) that designs and builds humanoid robotic hands and tactile sensing gloves: the Proception Hand (ProHand), a human-scale tendon-driven hand with whole-hand skin, the Proception Glove (ProGlove), a dense tactile-sensing textile glove, and the ProWristCam. Developers integrate the hardware through first-party SDKs published on GitHub: C++, Python, Rust and Android client libraries that talk to a local headless IPC host driver over ZeroMQ, with the wire protocol defined in Cap''n Proto schemas, plus MuJoCo MJCF/URDF simulation models and a Manus glove teleoperation tool. There is no hosted web API; the developer documentation requires sign-in.'
image: https://www.proception.ai/api/website-assets/product/2ba28cfb-3202-493a-906e-20d9aca2af7c/grid/IMG_0300.webp
layout: provider
modified: '2026-12-23'
name: Proception
nav: Providers
network: true
overview: 'Proception is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Humanoid Robots, Robotic Hands, and Tactile Sensing.


  Proception''s developer surface includes CLI, changelog, getting-started guide, documentation, support, YouTube channel, and 24 more developer resources.'
plans:
- name: Proception Plans Pricing
  plan_count: 0
  slug: proception-inc-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Proception Rate Limits
  slug: proception-inc-rate-limits
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 26.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.16
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 69.6
    operational_transparency: 33.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Proception Domain Security
  slug: proception-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Proception Vulnerability Disclosure
  slug: proception-inc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: proception-inc
tags:
- Company
- Robotics
- Humanoid Robots
- Robotic Hands
- Tactile Sensing
- Hardware
- SDK
- Simulation
website: https://www.proception.ai/
---
