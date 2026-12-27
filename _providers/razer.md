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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Razer Chroma REST API for controlling 16.8-million-color RGB lighting effects across Chroma-enabled keyboards, mice, headsets, mousepads, keypads and ChromaLink devices. Clients POST application info '
  name: Razer Chroma RGB REST API
  slug: razer-chroma-rgb-rest-api
- description: Razer Gold developer and partner program payment API for monetizing games and apps with Razer Gold virtual currency across 19 currencies and 5 million channel touchpoints, with fraud and chargeback pr
  name: Razer Gold API
  slug: razer-gold-api
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.razer.com/blog/feed
- group: auth
  href: https://artifacts.apis.io/razer/security/razer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/razer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://razer.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.razer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.wyvrn.com/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/razerofficial
- group: company
  title: ''
  type: Blog
  url: https://www.razer.com/blog
- group: operate
  title: ''
  type: Support
  url: https://mysupport.razer.com/
- group: build
  href: https://artifacts.apis.io/razer/packages/razer-packages.yml
  title: ''
  type: Packages
  url: packages/razer-packages.yml
- group: build
  href: https://artifacts.apis.io/razer/packages/razer-packages.yml
  title: ''
  type: SDKs
  url: packages/razer-packages.yml
- group: auth
  href: https://artifacts.apis.io/razer/authentication/razer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/razer-authentication.yml
- group: design
  href: https://artifacts.apis.io/razer/conventions/razer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/razer-conventions.yml
- group: design
  href: https://artifacts.apis.io/razer/lifecycle/razer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/razer-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/razer/llms/razer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/razer-llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/razerofficial/synapse-cli-skills
created: '2026-07-17'
description: Razer is a global lifestyle brand for gamers that designs gaming hardware (Blade laptops, mice, keyboards, headsets and other peripherals), software (Synapse, Cortex) and services. For developers Razer operates the WYVRN immersive gaming platform, exposing the Razer Chroma RGB SDK and REST API for controlling 16.8-million-color lighting across devices, the Razer Sensa HD Haptics and THX Spatial Audio SDKs, Razer ID for user sign-in, and the Razer Gold / Razer Silver virtual-currency payment and rewards APIs for in-app monetization across 34,000+ integrated games and apps.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/razer.png
layout: provider
modified: '2026-10-06'
name: Razer
nav: Providers
network: true
overview: 'Razer is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Gaming, Hardware, and Peripherals.


  Razer''s developer surface includes documentation, engineering blog, support, authentication, and 11 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.01
      facet: regulatory
      mean: 19.5
      score: 6.1
      weight: 0.15
    base: 18.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.03
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 50.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/razer/razer-2026-09-02T152931.png
security:
- kind: authentication
  name: Razer Authentication
  slug: razer-authentication
  summary_line: none/custom-credentials/user-sign-in · 3 schemes
- kind: domain-security
  name: Razer Domain Security
  slug: razer-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: razer
tags:
- Company
- Consumer
- Gaming
- Hardware
- Peripherals
- RGB Lighting
- Haptics
- Payments
- Developer Platform
- SDK
website: https://razer.com/
---
