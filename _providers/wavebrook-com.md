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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/wavebrook-com/llms/wavebrook-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wavebrook-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/wavebrook-com/well-known/wavebrook-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wavebrook-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wavebrook-com/hosts/wavebrook-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wavebrook-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wavebrook-com/vendors/wavebrook-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wavebrook-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/wavebrook-com/packages/wavebrook-com-packages.yml
  title: ''
  type: SDKs
  url: packages/wavebrook-com-packages.yml
- group: build
  href: https://artifacts.apis.io/wavebrook-com/packages/wavebrook-com-packages.yml
  title: ''
  type: Packages
  url: packages/wavebrook-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wavebrook.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.wavebrook.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wavebrook.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://dashboard.wavebrook.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wavebrook.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wavebrook
- group: auth
  href: https://artifacts.apis.io/wavebrook-com/security/wavebrook-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wavebrook-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wavebrook.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://console.wavebrook.com/api/mcp
  - status: 200
    url: https://wavebrook.com/
  reason: partner-login
  state: gated
created: '2026-11-28'
description: Wavebrook Analytics Ltd provides a platform that pays Android and iOS app publishers for anonymous mobile network data collected with user consent. By integrating the NetSignal SDK, developers can monetize network measurements without ads or intrusive UI, helping improve mobile network performance worldwide. The service offers privacy‑focused data handling, clear revenue sharing, and developer‑friendly documentation.
image: https://wavebrook.com/og-image.png
layout: provider
modified: '2026-11-28'
name: Wavebrook
nav: Providers
network: true
overview: 'Wavebrook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile, Data, SDK, and Monetization.


  Wavebrook''s developer surface includes support, documentation, and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 14.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wavebrook Domain Security
  slug: wavebrook-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wavebrook-com
tags:
- Company
- Mobile
- Data
- SDK
- Monetization
website: https://wavebrook.com/
---
