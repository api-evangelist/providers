---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Bitrig provides an AI‑powered platform for building native Swift applications. The public documentation is at https://bitrig.com/blog/guides. No machine‑readable contract was found.
  name: Bitrig API
  slug: bitrig-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/bitrig/vendors/bitrig-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bitrig-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/bitrig/plans/bitrig-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bitrig-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/bitrig/security/bitrig-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bitrig-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bitrig/well-known/bitrig-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bitrig-security.txt
- group: agent
  href: https://artifacts.apis.io/bitrig/well-known/bitrig-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitrig-well-known.yml
- group: other
  href: https://artifacts.apis.io/bitrig/hosts/bitrig-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitrig-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bitrig.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bitrig.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://bitrig.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://bitrig.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bitrig.com/
- group: auth
  href: https://artifacts.apis.io/bitrig/security/bitrig-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bitrig-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bitrig/security/bitrig-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitrig-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitrig.com
coverage:
  checked: '2026-12-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC/WSDL contracts were discovered despite public documentation pages.
  evidence:
  - status: 0
    url: https://api.bitrig.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Bitrig builds native Swift applications powered by AI, enabling developers to describe desired app features and automatically generate production‑ready Swift code for iOS, macOS, watchOS, and iPadOS. Founded by co‑creators of SwiftUI and longtime members of Apple’s SwiftUI team, Bitrig offers a platform that turns high‑level design concepts into fully functional apps ready for App Store submission. Backed by Y‑Combinator, the company focuses on accelerating app development through AI‑driven code synthesis, providing widgets, live activities, and other Apple ecosystem integrations.
image: https://framerusercontent.com/assets/a4h0d6TvxTfmSkItYVxnhO3g9s.png
layout: provider
modified: '2026-12-10'
name: Bitrig
nav: Providers
network: true
overview: 'Bitrig is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Swift, iOS, and macOS.


  Bitrig''s developer surface includes pricing, engineering blog, documentation, and 11 more developer resources.'
plans:
- name: Bitrig Plans Pricing
  plan_count: 4
  slug: bitrig-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 20.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.13
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 22.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bitrig Domain Security
  slug: bitrig-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bitrig Vulnerability Disclosure
  slug: bitrig-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bitrig
tags:
- Company
- Artificial Intelligence
- Swift
- iOS
- macOS
- App Development
website: https://bitrig.com
---
