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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/qrcode-io/llms/qrcode-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qrcode-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/qrcode-io/well-known/qrcode-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qrcode-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/qrcode-io/hosts/qrcode-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qrcode-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/qrcode-io/vendors/qrcode-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qrcode-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qrcode-io/security/qrcode-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qrcode-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qrcode.io/
coverage:
  checked: '2026-11-22'
  detail: The provider offers only a QR code generator website with no public API documentation.
  evidence:
  - status: 200
    url: https://qrcode.io
  reason: no-developer-program
  state: none
created: '2026-11-22'
description: QRCode.io provides a free QR code generator offering static QR codes that never expire and dynamic QR codes with analytics. Users can create QR codes for URLs, Wi‑Fi, vCards, menus, and more, downloading high‑resolution PNG or SVG files. Dynamic plans start at $3.99 / month with a 15‑day free trial, offering edit‑able destinations and scan tracking. The service boasts over 26,000 registered users and 290,000+ scans tracked since 2024.
layout: provider
modified: '2026-11-22'
name: QRCode.io
nav: Providers
network: true
overview: QRCode.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include QR Codes, Generator, Free, Dynamic, and Static.
random_paper: 19
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.32
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QRCode.io Domain Security
  slug: qrcode-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: qrcode-io
tags:
- QR Codes
- Generator
- Free
- Dynamic
- Static
website: https://qrcode.io/
---
