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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for VNISH Global firmware management and device control, as documented in the developer guides.
  name: VNISH Global API
  slug: vnish-global-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/vnish-global/changelog/vnish-global-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vnish-global-changelog.yml
- group: agent
  href: https://artifacts.apis.io/vnish-global/llms/vnish-global-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vnish-global-llms.txt
- group: auth
  href: https://artifacts.apis.io/vnish-global/well-known/vnish-global-vnish-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vnish-global-vnish-security.txt
- group: auth
  href: https://artifacts.apis.io/vnish-global/well-known/vnish-global-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vnish-global-security.txt
- group: agent
  href: https://artifacts.apis.io/vnish-global/well-known/vnish-global-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vnish-global-well-known.yml
- group: other
  href: https://artifacts.apis.io/vnish-global/hosts/vnish-global-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vnish-global-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://vnish.global/ar/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://vnish.global/releases/
- group: auth
  href: https://artifacts.apis.io/vnish-global/security/vnish-global-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vnish-global-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vnish-global/security/vnish-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vnish-global-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vnish.global/
- group: docs
  title: ''
  type: Documentation
  url: https://vnish.global/academy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vnish.global/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vnish.global/terms/
- group: operate
  title: ''
  type: Support
  url: https://t.me/vnish_global_support
coverage:
  checked: '2026-11-28'
  detail: Developer documentation is HTML only and provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://vnish.global/academy/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: VNISH Global provides professional mining firmware that transforms existing ASIC hardware into more profitable hashpower. The platform offers a control layer for miners worldwide, supporting multiple models, languages, and regions. It includes installation guides, fleet management tools, and a catalog of firmware builds, aiming to increase efficiency and profitability for cryptocurrency mining operations.
image: https://vnish.global/assets/social/vnish-global-og-1200x630.jpg
layout: provider
modified: '2026-11-28'
name: VNISH Global
nav: Providers
network: true
overview: 'VNISH Global is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mining, Firmware, ASIC, Cryptocurrency, and Control Layer.


  VNISH Global''s developer surface includes changelog, documentation, support, and 12 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 16.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.47
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VNISH Global Domain Security
  slug: vnish-global-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: VNISH Global Vulnerability Disclosure
  slug: vnish-global-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vnish-global
tags:
- Mining
- Firmware
- ASIC
- Cryptocurrency
- Control Layer
website: https://vnish.global/
---
