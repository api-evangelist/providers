---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
api_count: 1
apis:
- description: REST API to generate accurate body measurements and a 3D avatar from a person's stats, and (with two photos) body composition and posture data. Requests use a secret API key in the Authorization heade
  name: Bodygram Platform API
  slug: bodygram-platform-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.bodygram.com/en/press
- group: company
  title: ''
  type: Website
  url: https://bodygram.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.bodygram.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bodygram.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bodygram.com/platform/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bodygram.com/platform
- group: start
  title: ''
  type: SignUp
  url: https://www.platform.bodygram.com/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://platform.bodygram.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bodygram
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bodygram.com/en/policies
- group: operate
  title: ''
  type: Support
  url: https://bodygram.com/en/contact-form
- group: build
  href: https://artifacts.apis.io/original/packages/original-packages.yml
  title: ''
  type: Packages
  url: packages/original-packages.yml
- group: build
  href: https://artifacts.apis.io/original/packages/original-packages.yml
  title: ''
  type: SDKs
  url: packages/original-packages.yml
- group: design
  href: https://artifacts.apis.io/original/components/original-components.yml
  title: ''
  type: Components
  url: components/original-components.yml
- group: agent
  href: https://artifacts.apis.io/original/llms/original-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/original-llms.txt
- group: auth
  href: https://artifacts.apis.io/original/security/original-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/original-domain-security.yml
created: '2026-07-17'
description: Bodygram is an AI-powered body measurement company whose technology extracts 35+ body measurements, body composition, posture data, and a 3D avatar from a smartphone photo or a person's basic stats. The Bodygram Platform API and the Body2Fit and Headless JavaScript SDKs let retail, fashion, uniform, health, and wellness businesses embed accurate sizing and body scanning into their own apps and websites to increase conversion and reduce returns. Surfaced as a 500 Global portfolio company and enriched from Bodygram's public developer surface (docs.bodygram.com).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/original.png
layout: provider
modified: '2026-10-06'
name: Bodygram
nav: Providers
network: true
overview: 'Bodygram is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Body Measurement, Computer Vision, Artificial Intelligence, and Sizing.


  Bodygram''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, pricing, support, and 9 more developer resources.'
random_paper: 13
scopes:
- name: Bodygram Scopes
  scope_count: 2
  slug: original-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 12.1
      score: 18.5
      weight: 0.15
    base: 24.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.28
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 25.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/original/original-2026-08-07T190948.png
security:
- kind: authentication
  name: Bodygram Authentication
  slug: original-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Bodygram Domain Security
  slug: original-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: original
tags:
- Company
- Body Measurement
- Computer Vision
- Artificial Intelligence
- Sizing
- Retail
- 3D Avatar
- Health
- SDK
website: https://bodygram.com
---
