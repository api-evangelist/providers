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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/nexite/security/nexite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexite.io
created: '2026-07-17'
description: 'Nexite is a retail technology company (website nexite.io) surfaced through the API Evangelist network as a portfolio company of Battery Ventures. It operates in the connected-retail / IoT-for-physical-retail space. This profile was added as a stub lead and has been through one local enrichment pass: the public web presence is live but fully gated behind a bot / CAPTCHA challenge, and no public developer portal, API documentation, OpenAPI specification, SDKs, or discovery (/.well-known/) surface could be reached. No public API surface is catalogued at this time; the entry is retained as a company record pending a discoverable API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nexite.png
layout: provider
modified: '2026-07-20'
name: Nexite
nav: Providers
network: true
overview: Nexite is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Retail Technology, IoT, and Connected Retail.
random_paper: 13
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.72
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nexite/nexite-2026-08-07T185148.png
security:
- kind: domain-security
  name: Nexite Domain Security
  slug: nexite-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nexite
tags:
- Company
- Retail
- Retail Technology
- IoT
- Connected Retail
website: https://nexite.io
---
