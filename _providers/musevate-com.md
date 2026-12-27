---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Musevate provides AI video generation via a REST API (details in documentation).
  name: Musevate API
  slug: musevate-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/musevate-com/plans/musevate-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/musevate-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://musevate.com/trust
- group: agent
  href: https://artifacts.apis.io/musevate-com/llms/musevate-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/musevate-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/musevate-com/well-known/musevate-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/musevate-com-security.txt
- group: agent
  href: https://artifacts.apis.io/musevate-com/well-known/musevate-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/musevate-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/musevate-com/hosts/musevate-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/musevate-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/musevate-com/vendors/musevate-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/musevate-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://musevate.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://musevate.com/terms
- group: operate
  title: ''
  type: Support
  url: https://musevate.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://musevate.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://musevate.com/pricing
- group: start
  title: ''
  type: Login
  url: https://musevate.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://musevate.com/docs
- group: auth
  href: https://artifacts.apis.io/musevate-com/security/musevate-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/musevate-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/musevate-com/security/musevate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/musevate-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://musevate.com/
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite public documentation.
  evidence:
  - status: 404
    url: https://musevate.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Musevate is an AI video generation platform that lets creators and teams turn text and images into professional videos. It routes requests across multiple AI video models, offering flexible pricing, refunds, and a studio environment for seamless content creation. The service emphasizes ease of use, model selection transparency, and integration with various AI providers to deliver high‑quality video output for creators.
image: https://musevate.com/opengraph-image
layout: provider
modified: '2026-11-18'
name: Musevate
nav: Providers
network: true
overview: 'Musevate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video, Generation, Platform, and Creators.


  Musevate''s developer surface includes support, pricing, documentation, and 14 more developer resources.'
plans:
- name: Musevate Plans Pricing
  plan_count: 4
  slug: musevate-com-plans-pricing
random_paper: 38
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 25.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Musevate Domain Security
  slug: musevate-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Musevate Vulnerability Disclosure
  slug: musevate-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: musevate-com
tags:
- Artificial Intelligence
- Video
- Generation
- Platform
- Creators
website: https://musevate.com/
---
