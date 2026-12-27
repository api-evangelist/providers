---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST backend for the Neuracore robot-learning platform, consumed by the official Neuracore Python SDK and CLI. Handles authentication, organizations, datasets, training runs and policy inference. Auth
  name: Neuracore Platform API
  slug: neuracore-platform-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/neuracore/plans/neuracore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neuracore-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.neuracore.com/resources/articles
- group: auth
  href: https://artifacts.apis.io/neuracore/security/neuracore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuracore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neuracore.com
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/NeuracoreAI/neuracore/tree/main/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/NeuracoreAI/neuracore/blob/main/docs/tutorial.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NeuracoreAI
- group: commercial
  title: ''
  type: Pricing
  url: https://neuracore.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://neuracore.com/auth/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neuracore.com/terms
- group: build
  href: https://artifacts.apis.io/neuracore/packages/neuracore-packages.yml
  title: ''
  type: Packages
  url: packages/neuracore-packages.yml
- group: build
  href: https://artifacts.apis.io/neuracore/packages/neuracore-packages.yml
  title: ''
  type: SDKs
  url: packages/neuracore-packages.yml
- group: build
  href: https://artifacts.apis.io/neuracore/cli/neuracore-cli.yml
  title: ''
  type: CLI
  url: cli/neuracore-cli.yml
- group: auth
  href: https://artifacts.apis.io/neuracore/authentication/neuracore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neuracore-authentication.yml
- group: design
  href: https://artifacts.apis.io/neuracore/conventions/neuracore-conventions.yml
  title: ''
  type: Conventions
  url: conventions/neuracore-conventions.yml
- group: agent
  href: https://artifacts.apis.io/neuracore/llms/neuracore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neuracore-llms.txt
- group: design
  href: https://artifacts.apis.io/neuracore/lifecycle/neuracore-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/neuracore-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/neuracore/changelog/neuracore-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/neuracore-changelog.yml
created: '2026-07-17'
description: Neuracore is an end-to-end cloud platform for robot skill creation. Teams use it to collect teleoperation demonstrations, curate and version datasets, train imitation-learning and reinforcement-learning policies, and deploy them to production robots for real-time inference. The platform is driven by an official Python SDK and command-line interface (pip install neuracore) that stream 14 first-class data modalities to the Neuracore cloud backend at api.neuracore.com, plus a Rust data daemon for high-throughput recording. Founded by Stephen James and backed by Earlybird, Neuracore is used by robotics teams including Anvil Robotics, AIRA, Flexiv and Scale AI.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/neuracore.png
layout: provider
modified: '2026-10-06'
name: Neuracore
nav: Providers
network: true
overview: 'Neuracore is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Robot Learning, Machine Learning, and Imitation Learning.


  Neuracore''s developer surface includes engineering blog, documentation, getting-started guide, pricing, signup flow, CLI, authentication, and 11 more developer resources.'
plans:
- name: Neuracore Plans Pricing
  plan_count: 2
  slug: neuracore-plans-pricing
random_paper: 4
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 28.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.31
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 28.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/neuracore/neuracore-2026-08-07T185013.png
security:
- kind: authentication
  name: Neuracore Authentication
  slug: neuracore-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Neuracore Domain Security
  slug: neuracore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neuracore
tags:
- Company
- Robotics
- Robot Learning
- Machine Learning
- Imitation Learning
- Reinforcement Learning
- Teleoperation
- Artificial Intelligence
- SDK
- Python
website: https://neuracore.com
---
