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
    agent_skills: documented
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
    idempotency: documented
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
  score: 23.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AstroService API provides endpoints for natal chart calculations and related astrological data.
  name: AstroService API
  slug: astroservice-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/freeastroapi-com/plans/freeastroapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freeastroapi-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/freeastroapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/freeastroapi-com/conventions/freeastroapi-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/freeastroapi-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/freeastroapi-com/conventions/freeastroapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/freeastroapi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/freeastroapi-com/authentication/freeastroapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freeastroapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/freeastroapi-com/conformance/freeastroapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freeastroapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freeastroapi-com/llms/freeastroapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freeastroapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/freeastroapi-com/well-known/freeastroapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freeastroapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/freeastroapi-com/hosts/freeastroapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freeastroapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/freeastroapi-com/vendors/freeastroapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freeastroapi-com-vendors.yml
- group: build
  title: ''
  type: Postman
  url: https://god.gw.postman.com/run-collection/52137099-77d2f593-7220-44f0-9997-3d9edb5fa101?action=collection%2Ffork&source=rip_markdown&collection-url=entityId%3D52137099-77d2f593-7220-44f0-9997-3d9edb5fa101%26entityType%3Dcollection%26workspaceId%3D002a7d58-21a4-45fc-8cec-1dc5a0affae5&env%5BAstro%20API%20-%20Production%5D=W3sia2V5IjoiYmFzZV91cmwiLCJ2YWx1ZSI6Imh0dHBzOi8vYXBpLmZyZWVhc3Ryb2FwaS5jb20iLCJ0eXBlIjoiZGVmYXVsdCIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiYXBpX2tleSIsInZhbHVlIjoiIiwidHlwZSI6ImRlZmF1bHQiLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImNpdHlfcXVlcnkiLCJ2YWx1ZSI6InBhcmlzIiwidHlwZSI6ImRlZmF1bHQiLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6ImNvdW50cnlfY29kZSIsInZhbHVlIjoiRlIiLCJ0eXBlIjoiZGVmYXVsdCIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoiY2l0eV9uYW1lIiwidmFsdWUiOiJQYXJpcyIsInR5cGUiOiJkZWZhdWx0IiwiZW5hYmxlZCI6dHJ1ZX0seyJrZXkiOiJsYXQiLCJ2YWx1ZSI6IjQ4Ljg1NjYiLCJ0eXBlIjoiZGVmYXVsdCIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoibG5nIiwidmFsdWUiOiIyLjM1MjIiLCJ0eXBlIjoiZGVmYXVsdCIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoidHpfc3RyIiwidmFsdWUiOiJFdXJvcGUvUGFyaXMiLCJ0eXBlIjoiZGVmYXVsdCIsImVuYWJsZWQiOnRydWV9LHsia2V5IjoicmVwb3J0X2pvYl9pZCIsInZhbHVlIjoicmVwbGFjZS1hZnRlci1jYXB0dXJlIiwidHlwZSI6ImRlZmF1bHQiLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6InJhbmdlX3N0YXJ0IiwidmFsdWUiOiIyMDI2LTEwLTAxIiwidHlwZSI6ImRlZmF1bHQiLCJlbmFibGVkIjp0cnVlfSx7ImtleSI6InJhbmdlX2VuZCIsInZhbHVlIjoiMjAyNi0xMC0zMSIsInR5cGUiOiJkZWZhdWx0IiwiZW5hYmxlZCI6dHJ1ZX1d
- group: start
  title: ''
  type: Login
  url: https://www.freeastroapi.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FreeAstroApi
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.freeastroapi.com/changelog
- group: auth
  href: https://artifacts.apis.io/freeastroapi-com/security/freeastroapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freeastroapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freeastroapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.freeastroapi.com/docs
- group: docs
  title: ''
  type: Guides
  url: https://www.freeastroapi.com/guide
- group: commercial
  title: ''
  type: Pricing
  url: https://www.freeastroapi.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://stats.uptimerobot.com/0E0KFhq8CR
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.freeastroapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.freeastroapi.com/privacy
- group: commercial
  href: https://artifacts.apis.io/freeastroapi-com/terms/freeastroapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/freeastroapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/freeastroapi-com/privacy/freeastroapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/freeastroapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/freeastroapi-com/eligibility/freeastroapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/freeastroapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/freeastroapi-com/ai-preferences/freeastroapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/freeastroapi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/freeastroapi-com/data-license/freeastroapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/freeastroapi-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.uptimerobot.com/openapi.yaml
  - status: null
    url: https://api.freeastroapi.com/openapi.json
  - status: 401
    url: https://api.freeastroapi.com/mcp
  - status: 200
    url: https://freeastroapi.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: FreeAstroAPI provides a high-performance, developer-friendly Astrology API that enables precise calculations of natal charts, transits, and synastry. Built for developers, it offers fast, accurate astrological data through a modern RESTful interface, supporting integration into apps, websites, and services that require detailed astrological insights.
image: https://www.freeastroapi.com/og-image.jpg
layout: provider
modified: '2026-10-30'
name: freeastroapi-com
nav: Providers
network: true
overview: 'freeastroapi-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Astrology, Developers, and Data.


  freeastroapi-com''s developer surface includes authentication, changelog, documentation, pricing, and 23 more developer resources.'
plans:
- name: freeastroapi-com Plans Pricing
  plan_count: 3
  slug: freeastroapi-com-plans-pricing
random_paper: 9
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 33.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.7
  coverage:
    artifact_dirs: 20
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 64.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.7
  provenance:
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freeastroapi-com/freeastroapi-com-2026-11-03T132330.png
security:
- kind: authentication
  name: freeastroapi-com Authentication
  slug: freeastroapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: freeastroapi-com Domain Security
  slug: freeastroapi-com-domain-security
  summary_line: TLSv1.3
slug: freeastroapi-com
tags:
- Company
- Astrology
- Developers
- Data
website: https://freeastroapi.com/
---
