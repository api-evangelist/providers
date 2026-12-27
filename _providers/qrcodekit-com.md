---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for QRCodeKIT dynamic QR code generation and analytics.
  name: QRCodeKIT API
  slug: qrcodekit-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/qrcodekit-com/plans/qrcodekit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qrcodekit-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://qrcodekit.com/report-abuse/
- group: agent
  href: https://artifacts.apis.io/qrcodekit-com/llms/qrcodekit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qrcodekit-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/qrcodekit-com/well-known/qrcodekit-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qrcodekit-com-security.txt
- group: auth
  href: https://artifacts.apis.io/qrcodekit-com/well-known/qrcodekit-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qrcodekit-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/qrcodekit-com/well-known/qrcodekit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qrcodekit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/qrcodekit-com/hosts/qrcodekit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qrcodekit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/qrcodekit-com/vendors/qrcodekit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qrcodekit-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qrcodekit
- group: auth
  href: https://artifacts.apis.io/qrcodekit-com/security/qrcodekit-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/qrcodekit-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/qrcodekit-com/security/qrcodekit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qrcodekit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qrcodekit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://qrcodekit.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://qrcodekit.com/docs/api-reference/
- group: commercial
  title: ''
  type: Pricing
  url: https://qrcodekit.com/pricing
created: '2026-11-22'
description: QRCodeKIT, originally launched as uQR.me in 2009, is a leading dynamic QR code generator platform. Over 1 million companies worldwide use its services to create, manage, and track QR code campaigns. The platform offers features like QR code analytics, custom branding, and integration with marketing tools. QRCodeKIT continues to innovate with augmented reality QR codes and provides a free 7‑day Pro trial for new users.
layout: provider
modified: '2026-11-22'
name: QRCodeKIT
nav: Providers
network: true
overview: 'QRCodeKIT is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include QR Codes, Dynamic QR, Marketing, and Analytics.


  QRCodeKIT''s developer surface includes documentation, API reference, pricing, and 12 more developer resources.'
plans:
- name: QRCodeKIT Plans Pricing
  plan_count: 1
  slug: qrcodekit-com-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 16.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QRCodeKIT Domain Security
  slug: qrcodekit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: QRCodeKIT Vulnerability Disclosure
  slug: qrcodekit-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: qrcodekit-com
tags:
- QR Codes
- Dynamic QR
- Marketing
- Analytics
website: https://qrcodekit.com/
---
