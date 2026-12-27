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
- description: RepRisk provides risk data APIs (metrics, news, ESG) as described on their website.
  name: RepRisk API
  slug: reprisk-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/reprisk/hosts/reprisk-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reprisk-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reprisk.com/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reprisk.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.reprisk.com/media/pages/insights/resources/methodology/2308035955-1797570542/hexagon.jpg
- group: auth
  href: https://artifacts.apis.io/reprisk/security/reprisk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reprisk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reprisk.com
coverage:
  checked: '2026-12-20'
  detail: OpenAPI spec at https://api.reprisk.com/openapi.json returns 401 Unauthorized, indicating the API is behind authentication.
  evidence:
  - status: 401
    url: https://api.reprisk.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-20'
description: RepRisk provides data-as-a-service solutions that help organizations monitor and manage reputational risk. Their platform aggregates public and proprietary data to deliver real‑time risk scores, alerts, and analytics for companies, investors, and compliance teams. By offering APIs that expose risk metrics, news, and ESG indicators, RepRisk enables clients to embed reputation intelligence into workflows, due‑diligence processes, and regulatory reporting, supporting responsible business conduct worldwide.
image: https://www.reprisk.com/wp-content/uploads/2023/01/logo.png
layout: provider
modified: '2026-12-20'
name: RepRisk
nav: Providers
network: true
overview: RepRisk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data as a Service, Reputation, ESG, and Risk Management.
random_paper: 8
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.07
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RepRisk Domain Security
  slug: reprisk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reprisk
tags:
- Company
- Data as a Service
- Reputation
- ESG
- Risk Management
website: https://www.reprisk.com
---
