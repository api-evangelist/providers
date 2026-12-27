---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/telekinesisai/security/telekinesisai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telekinesisai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://telekinesis.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.telekinesis.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.telekinesis.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.telekinesis.ai/skills/overview.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.telekinesis.ai/getting-started/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://platform.telekinesis.ai/api-keys
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/telekinesis-ai
- group: operate
  title: ''
  type: Support
  url: https://telekinesis.ai/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.telekinesis.ai/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.telekinesis.ai/legal/privacy.html
- group: build
  href: https://artifacts.apis.io/telekinesisai/packages/telekinesisai-packages.yml
  title: ''
  type: Packages
  url: packages/telekinesisai-packages.yml
- group: build
  href: https://artifacts.apis.io/telekinesisai/packages/telekinesisai-packages.yml
  title: ''
  type: SDKs
  url: packages/telekinesisai-packages.yml
- group: auth
  href: https://artifacts.apis.io/telekinesisai/authentication/telekinesisai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/telekinesisai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/telekinesisai/llms/telekinesisai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/telekinesisai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/telekinesisai/terms/telekinesisai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/telekinesisai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/telekinesisai/privacy/telekinesisai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/telekinesisai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/telekinesisai/eligibility/telekinesisai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/telekinesisai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/telekinesisai/ai-preferences/telekinesisai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/telekinesisai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/telekinesisai/data-license/telekinesisai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/telekinesisai-data-license.yml
created: '2026-07-17'
description: Telekinesis is a Physical AI company building a unified Python SDK and large-scale "skill library" for industrial robotics and computer vision. Its composable skills span perception (2D/3D detection, segmentation, 6D pose estimation, point clouds), planning, control, reinforcement learning, and Vision-Language-Model agents that orchestrate complete robotics systems. Developers install the official telekinesis-ai SDK from PyPI, authenticate with an API key from platform.telekinesis.ai, and run skills either cloud-hosted or on-premise. The stack includes BabyROS (a lightweight ROS-style pub/sub middleware on Zenoh), a Data Engine for synthetic dataset generation, and NVIDIA Isaac Sim integration for simulation-to-real transfer. Telekinesis targets high-mix manufacturing use cases such as assembly, machine tending, bin picking, CNC loading, and inspection, and is a Techstars portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/telekinesisai.png
layout: provider
modified: '2026-07-21'
name: Telekinesis.ai
nav: Providers
network: true
overview: 'Telekinesis.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Computer Vision, Physical AI, and Industrial Automation.


  Telekinesis.ai''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, authentication, and 14 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 24.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.34
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 24.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/telekinesisai/telekinesisai-2026-09-02T162738.png
security:
- kind: authentication
  name: Telekinesis.ai Authentication
  slug: telekinesisai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Telekinesis.ai Domain Security
  slug: telekinesisai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: telekinesisai
tags:
- Company
- Robotics
- Computer Vision
- Physical AI
- Industrial Automation
- Manufacturing Automation
- 6D Pose Estimation
- Motion Planning
- Reinforcement Learning
- Python SDK
- Embodied Intelligence
- Agents
website: https://telekinesis.ai/
---
