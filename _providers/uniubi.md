---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API of Uniubi's WO application development service platform (应用开发服务平台), the IoT cloud service platform for Uniubi devices. Documented on api.uni-ubi.com (VuePress, V2.1 recommended, V2.0 and V1.0
  name: Uniubi WO Platform API
  slug: uniubi-wo-platform-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/uniubi/rate-limits/uniubi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uniubi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uniubi/plans/uniubi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uniubi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/uniubi/conventions/uniubi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uniubi-conventions.yml
- group: start
  href: https://artifacts.apis.io/uniubi/sandbox/uniubi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/uniubi-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/uniubi/authentication/uniubi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uniubi-authentication.yml
- group: design
  href: https://artifacts.apis.io/uniubi/lifecycle/uniubi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uniubi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/uniubi/errors/uniubi-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/uniubi-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/uniubi/llms/uniubi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uniubi-llms.txt
- group: other
  href: https://artifacts.apis.io/uniubi/hosts/uniubi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uniubi-hosts.yml
- group: build
  href: https://artifacts.apis.io/uniubi/packages/uniubi-packages.yml
  title: ''
  type: SDKs
  url: packages/uniubi-packages.yml
- group: build
  href: https://artifacts.apis.io/uniubi/packages/uniubi-packages.yml
  title: ''
  type: Packages
  url: packages/uniubi-packages.yml
- group: auth
  href: https://artifacts.apis.io/uniubi/security/uniubi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uniubi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.uniubi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.uniubi.com/developer/aiot
- group: docs
  title: ''
  type: Documentation
  url: https://www.uniubi.com/en/support/api
- group: operate
  title: ''
  type: Support
  url: https://www.uniubi.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.uniubi.com/about/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.uni-ubi.com/common/termsOfService.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.uni-ubi.com/common/personPrivacyPolicy.html
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/UniUbiGlobal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uni-ubi-global/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC_Eco1PdBj1zJxobbvuikNA
- group: other
  title: ''
  type: X-SecondaryMarket
  url: https://equityzen.com/company/uniubi
created: '2026-12-24'
description: Uniubi (Universal Ubiquitous AI Co., Ltd., 宇泛智能), headquartered in Hangzhou, China, is an AIoT company building facial recognition terminals, IP cameras, AI boxes, pedestrian gates, parking and forklift terminals, quadruped robots and AI agents for smart construction sites, campuses, buildings, communities and factories. Its developer programs cover an AIoT developer platform for device integration, cloud AI and IoT services, plus AI agent and embodied-intelligence developer offerings, with API documentation published for integrators.
image: https://www.uniubi.com/logo.svg
layout: provider
modified: '2026-12-24'
name: Uniubi
nav: Providers
network: true
overview: 'Uniubi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AIoT, Artificial Intelligence, Facial Recognition, and IoT.


  Uniubi''s developer surface includes sandbox, authentication, documentation, support, engineering blog, YouTube channel, and 17 more developer resources.'
plans:
- name: Uniubi Plans Pricing
  plan_count: 1
  slug: uniubi-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 4
  name: Uniubi Rate Limits
  slug: uniubi-rate-limits
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 17.9
      score: 12.7
      weight: 0.15
    base: 30.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.62
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 28.6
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Uniubi Authentication
  slug: uniubi-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Uniubi Domain Security
  slug: uniubi-domain-security
  summary_line: TLSv1.3
slug: uniubi
tags:
- Company
- AIoT
- Artificial Intelligence
- Facial Recognition
- IoT
- Computer Vision
- Robotics
- Access Control
website: https://www.uniubi.com/
---
