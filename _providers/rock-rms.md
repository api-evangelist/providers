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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Rock RMS platform
  name: Rock RMS API
  slug: rock-rms-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/rock-rms/plans/rock-rms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rock-rms-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/rock-rms/llms/rock-rms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rock-rms-llms.txt
- group: auth
  href: https://artifacts.apis.io/rock-rms/well-known/rock-rms-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rock-rms-security.txt
- group: auth
  href: https://artifacts.apis.io/rock-rms/well-known/rock-rms-rx-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rock-rms-rx-security.txt
- group: auth
  href: https://artifacts.apis.io/rock-rms/well-known/rock-rms-rockrms-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rock-rms-rockrms-security.txt
- group: auth
  href: https://artifacts.apis.io/rock-rms/well-known/rock-rms-community-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rock-rms-community-security.txt
- group: auth
  href: https://artifacts.apis.io/rock-rms/well-known/rock-rms-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rock-rms-api-security.txt
- group: agent
  href: https://artifacts.apis.io/rock-rms/well-known/rock-rms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rock-rms-well-known.yml
- group: other
  href: https://artifacts.apis.io/rock-rms/hosts/rock-rms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rock-rms-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://www.rockrms.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rockrms.com/privacy
- group: start
  title: ''
  type: Login
  url: https://www.rockrms.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.rockrms.com/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://community.rockrms.com/developer/changelog
- group: auth
  href: https://artifacts.apis.io/rock-rms/security/rock-rms-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rock-rms-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rock-rms/security/rock-rms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rock-rms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rockrms.com/
- group: docs
  title: ''
  type: Documentation
  url: https://community.rockrms.com/documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rockrms.com/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://community.rockrms.com/developer
- group: operate
  title: ''
  type: Support
  url: https://community.rockrms.com/chat
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://security.rockrms.com/api/mcp
  - status: 200
    url: https://rockrms.com/
  reason: partner-login
  state: gated
created: '2026-11-16'
description: Rock RMS provides an open-source, AI‑powered church management platform that helps ministries organize people, processes, and communication. It supports features such as check‑in, membership management, finance, event registration, digital publishing, and AI‑driven automation. Rock RMS serves churches of all sizes, offering both cloud‑hosted and self‑hosted options, and integrates with websites, mobile apps, and TV apps to deliver personalized experiences.
image: https://www.rockrms.com/Content/RockRMSv4/Social/rock-share-default.png
layout: provider
modified: '2026-11-16'
name: Rock RMS
nav: Providers
network: true
overview: 'Rock RMS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Church Management, Open Source, Artificial Intelligence, and Cloud.


  Rock RMS''s developer surface includes getting-started guide, changelog, documentation, pricing, support, and 16 more developer resources.'
plans:
- name: Rock RMS Plans Pricing
  plan_count: 1
  slug: rock-rms-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 25.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.03
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 23.8
  previous_composite: 26.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rock RMS Domain Security
  slug: rock-rms-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Rock RMS Vulnerability Disclosure
  slug: rock-rms-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: rock-rms
tags:
- Company
- Church Management
- Open Source
- Artificial Intelligence
- Cloud
website: https://www.rockrms.com/
---
