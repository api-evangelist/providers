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
  href: https://artifacts.apis.io/odwen/hosts/odwen-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/odwen-hosts.yml
- group: auth
  href: https://artifacts.apis.io/odwen/security/odwen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odwen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://odwen.co.in/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://odwen.co.in/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://odwen.co.in/privacy
coverage:
  checked: '2026-12-23'
  detail: odwen.co.in is a React marketplace for booking warehouse space whose only backend is its own app API at /admin-backend/api; the site (including /docs, /openapi.json, /llms.txt, which all return the same SPA shell) publishes no developer docs, API reference or contract, only marketing copy about ERP and "easy API connectivity".
  evidence:
  - status: 200
    url: https://odwen.co.in/
  - status: 200
    url: https://odwen.co.in/openapi.json
  - status: TLS error (certificate for ownerji.com)
    url: https://www.odwen.co.in
  - status: 404
    url: https://registry.npmjs.org/odwen
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: ODWEN (Odwen Technologies Private Limited, New Delhi) runs an on-demand warehousing marketplace and tech-enabled warehouse and supply chain network in India, letting businesses search for, choose and book shared warehouse space and letting owners list idle capacity. It also sells a proprietary technology suite covering order management (OMS), warehouse management (WMS), transport management (TMS) and site and asset tracking. It publishes no public API or developer documentation.
layout: provider
modified: '2026-12-23'
name: ODWEN
nav: Providers
network: true
overview: ODWEN is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Warehousing, Logistics, Supply Chain, and Warehouse Management.
random_paper: 21
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.04
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ODWEN Domain Security
  slug: odwen-domain-security
  summary_line: DMARC
slug: odwen
tags:
- Company
- Warehousing
- Logistics
- Supply Chain
- Warehouse Management
- India
website: https://odwen.co.in/
---
