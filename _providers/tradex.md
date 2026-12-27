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
- group: other
  href: https://artifacts.apis.io/tradex/hosts/tradex-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tradex-hosts.yml
- group: other
  href: https://artifacts.apis.io/tradex/vendors/tradex-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tradex-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tradex/security/tradex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tradexapp.co
coverage:
  checked: '2026-12-24'
  detail: tradexapp.co answers every path (/docs, /openapi.json, /llms.txt, /robots.txt, /.well-known/security.txt) with the same founders' note saying the Tradex consumer app was discontinued under India's PROGA 2025 and consumer operations remain shut; the announced B2B prediction-market game has no published API, SDK or docs.
  evidence:
  - status: 200
    url: https://tradexapp.co/
  - status: 200
    url: https://tradexapp.co/docs
  - status: 200
    url: https://tradexapp.co/openapi.json
  reason: defunct
  state: none
created: '2026-12-24'
description: Tradex is a Y Combinator-backed Indian company that ran a consumer prediction-market app (Tradex, tradexapp.co). Its founders have discontinued the consumer app following India's Promotion and Regulation of Online Gaming Act, 2025 (PROGA), and the site is now a holding page stating that consumer operations remain shut. The founders say they are building a free-to-play prediction market game for developers to integrate and an AI avatar and video production house, but no API, SDK or developer documentation has been published.
layout: provider
modified: '2026-12-24'
name: Tradex
nav: Providers
network: true
overview: Tradex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Prediction Markets, Gaming, Consumer App, and India.
random_paper: 8
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tradex Domain Security
  slug: tradex-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tradex
tags:
- Company
- Prediction Markets
- Gaming
- Consumer App
- India
- Discontinued
website: https://tradexapp.co
---
