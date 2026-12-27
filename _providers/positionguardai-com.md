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
- description: GraphQL endpoint providing schema for PositionGuard services.
  name: PositionGuard GraphQL API
  slug: positionguard-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/positionguardai-com/llms/positionguardai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/positionguardai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/positionguardai-com/hosts/positionguardai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/positionguardai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/positionguardai-com/vendors/positionguardai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/positionguardai-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://positionguardai.com/changelog
- group: auth
  href: https://artifacts.apis.io/positionguardai-com/security/positionguardai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/positionguardai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://positionguardai.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.positionguardai.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.positionguardai.com/
- group: operate
  title: ''
  type: Support
  url: https://positionguardai.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://positionguardai.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://positionguardai.com/terms
created: '2026-11-21'
description: PositionGuard is a privacy‑first location‑sharing platform that lets users share their presence with family, friends, teams, or events without exposing exact movements. It offers area‑based notifications, integrates with Home Assistant and Hubitat, and provides an open API with scoped keys for developers to build custom automations. The service is free, contains no ads, and does not sell user data.
image: https://positionguardai.com/img/og-share-2026-10b.png
layout: provider
modified: '2026-11-21'
name: PositionGuard
nav: Providers
network: true
overview: 'PositionGuard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Location Sharing, Privacy, Family, Smart Home, and Assistant.


  PositionGuard''s developer surface includes changelog, API reference, support, and 8 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.93
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PositionGuard Domain Security
  slug: positionguardai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: positionguardai-com
tags:
- Location Sharing
- Privacy
- Family
- Smart Home
- Assistant
website: https://positionguardai.com/
---
