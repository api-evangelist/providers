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
- description: TikTikLuck agent API providing game and account operations.
  name: TikTikLuck Agent API
  slug: tiktikluck-agent-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/tiktikluck-com/conformance/tiktikluck-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tiktikluck-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tiktikluck-com/llms/tiktikluck-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiktikluck-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tiktikluck-com/well-known/tiktikluck-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tiktikluck-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tiktikluck-com/hosts/tiktikluck-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tiktikluck-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tiktikluck-com/authentication/tiktikluck-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tiktikluck-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tiktikluck-com/security/tiktikluck-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiktikluck-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tiktikluck.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tiktikluck.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://www.tiktikluck.com/api/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tiktikluck.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tiktikluck.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.tiktikluck.com/help
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tiktikluck.com/guides
created: '2026-11-26'
description: TikTikLuck is a free games platform where users can swipe, play, and create games directly in the browser. It offers physics luck boards, skill puzzles, AI‑generated games, and a provably‑fair system using server‑seed commitments. Players earn and spend Luck Points without real money.
image: https://www.tiktikluck.com/og-image.png
layout: provider
modified: '2026-11-26'
name: TikTikLuck
nav: Providers
network: true
overview: 'TikTikLuck is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Platform, Free, Browser, and Luck.


  TikTikLuck''s developer surface includes authentication, documentation, API reference, support, getting-started guide, and 8 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 22.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TikTikLuck Authentication
  slug: tiktikluck-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TikTikLuck Domain Security
  slug: tiktikluck-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tiktikluck-com
tags:
- Gaming
- Platform
- Free
- Browser
- Luck
website: https://www.tiktikluck.com/
---
