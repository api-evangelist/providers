---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
  score: 18.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The gRPC surface a HARIX skill application uses to drive a CloudMinds cloud robot and to consume HARIX cloud AI. Five robotSkillApi services cover control (move/rotate/stop/emergency-stop, RCU reboot/
  name: HARIX Robot Skill API (gRPC)
  slug: harix-robot-skill-api
artifact_total: 6
asyncapis:
- description: ''
  name: Cloudminds Harix Events
  slug: cloudminds-harix-events
common:
- group: auth
  href: https://artifacts.apis.io/cloudminds/security/cloudminds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudminds-domain-security.yml
- group: company
  title: Dataa Robotics (formerly CloudMinds)
  type: Website
  url: https://www.dataarobotics.com/en
- group: start
  title: HARIX RDK Developer Portal
  type: DeveloperPortal
  url: https://harix.dataarobotics.com/#/index/community/home
- group: company
  title: Dataa Robotics News
  type: Blog
  url: https://www.dataarobotics.com/en/blog/index
- group: build
  title: HarixRDK
  type: GitHubOrganization
  url: https://github.com/HarixRDK
- group: build
  title: Cloudminds Robot Inc
  type: GitHubOrganization
  url: https://github.com/CloudmindsRobot
- group: operate
  title: Robot Support
  type: Support
  url: mailto:robotsupport@dataarobotics.com
- group: commercial
  title: 达闼官网隐私政策 (Privacy Policy, PDF, Chinese only)
  type: PrivacyPolicy
  url: https://www.dataarobotics.com/zh/Uploads/contact/%E8%BE%BE%E9%97%BC%E5%AE%98%E7%BD%91%E9%9A%90%E7%A7%81%E6%94%BF%E7%AD%96.pdf
- group: build
  href: https://artifacts.apis.io/cloudminds/packages/cloudminds-packages.yml
  title: CloudMinds Packages
  type: Packages
  url: packages/cloudminds-packages.yml
- group: build
  href: https://artifacts.apis.io/cloudminds/packages/cloudminds-packages.yml
  title: HARIX Skill Robot SDK (Python)
  type: SDKs
  url: packages/cloudminds-packages.yml
- group: other
  href: https://artifacts.apis.io/cloudminds/grpc/cloudminds-grpc-index.yml
  title: HARIX gRPC / protobuf3 contract
  type: Protobuf
  url: grpc/cloudminds-grpc-index.yml
- group: design
  href: https://artifacts.apis.io/cloudminds/conventions/cloudminds-conventions.yml
  title: HARIX gRPC conventions
  type: Conventions
  url: conventions/cloudminds-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cloudminds/authentication/cloudminds-authentication.yml
  title: HARIX authentication profile
  type: Authentication
  url: authentication/cloudminds-authentication.yml
- group: design
  href: https://artifacts.apis.io/cloudminds/data-model/cloudminds-data-model.yml
  title: HARIX protobuf data model
  type: DataModel
  url: data-model/cloudminds-data-model.yml
- group: design
  href: https://artifacts.apis.io/cloudminds/conformance/cloudminds-conformance.yml
  title: Standards conformance
  type: Conformance
  url: conformance/cloudminds-conformance.yml
- group: design
  href: https://artifacts.apis.io/cloudminds/lifecycle/cloudminds-lifecycle.yml
  title: Versioning and lifecycle
  type: Lifecycle
  url: lifecycle/cloudminds-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudminds/asyncapi/cloudminds-harix-events.yml
  title: HARIX push/callback event catalog
  type: Webhooks
  url: asyncapi/cloudminds-harix-events.yml
- group: commercial
  href: https://artifacts.apis.io/cloudminds/plans/cloudminds-plans-pricing.yml
  title: Plans and pricing
  type: Plans
  url: plans/cloudminds-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudminds/rate-limits/cloudminds-rate-limits.yml
  title: Rate limits
  type: RateLimits
  url: rate-limits/cloudminds-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/cloudminds/llms/cloudminds-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/cloudminds-llms.txt
- group: other
  href: https://artifacts.apis.io/cloudminds/privacy/cloudminds-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudminds-privacy-policy.yml
created: '2026-07-17'
description: CloudMinds — now operating as Dataa Robotics (达闼机器人股份有限公司) — is a cloud-robotics company founded in 2015, originally with dual headquarters in Beijing, China and Santa Clara/Irvine, California, and backed by SoftBank and Foxconn. It builds cloud-connected smart machines and the HARIX ("Human Augmented Robot Intelligence with eXtreme reality") cloud AI robot brain, operating cloud robots over its robot secure private network and a digital-twin simulation layer. Its developer offering is the HARIX Robot Development Kit (RDK) — an app behavior blueprint editor, motion/dance editor, scene-map tools, and a robot simulation/training platform — distributed through the HARIX RDK portal, the HarixRDK GitHub organization, and the official "harix" Python SDK on PyPI. CloudMinds publishes no OpenAPI and no public REST API; its machine-readable contract is gRPC/protobuf3 — 14 services and 88 RPCs across robot control, navigation, configuration, TTS, skill dispatch, speech recognition, vision
  recognition and NLU — shipped as compiled descriptors inside the first-party Python SDK. The US-facing cloudminds.com domain no longer answers; the live corporate surface is dataarobotics.com. Added to the U.S. BIS Entity List in May 2020.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudminds.png
layout: provider
modified: '2026-08-10'
name: CloudMinds
nav: Providers
network: true
overview: 'CloudMinds is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Robotics, Cloud Robotics, and Artificial Intelligence.


  The CloudMinds catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  CloudMinds'' developer surface includes engineering blog, support, authentication, and 18 more developer resources.'
plans:
- name: CloudMinds Plans Pricing
  plan_count: 0
  slug: cloudminds-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: CloudMinds Rate Limits
  slug: cloudminds-rate-limits
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 26.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.85
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 26.9
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloudminds/cloudminds-2026-10-11T103244.png
security:
- kind: authentication
  name: CloudMinds Authentication
  slug: cloudminds-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: CloudMinds Domain Security
  slug: cloudminds-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cloudminds
tags:
- Company
- Frontier Tech
- Robotics
- Cloud Robotics
- Artificial Intelligence
- Robot Development Kit
- HARIX
- gRPC
- Protobuf
- Robot Operating System
- Computer Vision
- Speech Recognition
website: https://www.dataarobotics.com/en
---
