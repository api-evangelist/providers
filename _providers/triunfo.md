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
  href: https://artifacts.apis.io/triunfo/hosts/triunfo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/triunfo-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.triunfo.com/politica-de-privacidade/
- group: auth
  href: https://artifacts.apis.io/triunfo/security/triunfo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triunfo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.triunfo.com/
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI or other machine‑readable contract found on the website or API hosts.
  evidence:
  - status: 404
    url: https://www.triunfo.com/openapi.json
  - status: 404
    url: https://api.triunfo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Triunfo is a Brazilian financial services platform offering investment and wealth management solutions. The company provides a suite of APIs that enable access to market data, portfolio management, transaction processing, and client onboarding. It targets both retail and institutional investors, delivering tools for account creation, asset allocation, performance reporting, and regulatory compliance. Triunfo aims to simplify financial operations through modern, secure, and well-documented web services, supporting integration with third‑party fintech applications and internal systems.
layout: provider
modified: '2026-12-23'
name: Triunfo
nav: Providers
network: true
overview: Triunfo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Investment, Wealth Management, and Fintech.
random_paper: 15
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 5.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.73
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Triunfo Domain Security
  slug: triunfo-domain-security
  summary_line: TLSv1.3
slug: triunfo
tags:
- Finance
- Investment
- Wealth Management
- Fintech
website: https://www.triunfo.com/
---
