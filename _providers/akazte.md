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
- description: Akazte provides ZATCA Phase 2 compliance APIs for digital invoicing, validation and reporting.
  name: Akazte API
  slug: akazte-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/akazte/hosts/akazte-hosts.yml
  title: ''
  type: Hosts
  url: hosts/akazte-hosts.yml
- group: auth
  href: https://artifacts.apis.io/akazte/security/akazte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akazte-domain-security.yml
coverage:
  detail: Documentation pages return HTML shells and no machine‑readable OpenAPI/AsyncAPI spec could be retrieved.
  evidence:
  - status: 200
    url: https://hello.akazte.com/openapi.json
  - status: 200
    url: https://hello.akazte.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Akazte provides ZATCA Phase 2 compliance solutions for Saudi Arabia, offering accredited digital invoicing services and integration tools for businesses to meet tax regulations. The company focuses on secure, scalable APIs that enable automated invoice generation, validation, and reporting, helping enterprises streamline tax compliance and reduce manual processing overhead.
layout: provider
modified: '2026-11-29'
name: Akazte
nav: Providers
network: true
overview: Akazte publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Invoicing, Saudi Arabia, and Tax Compliance.
random_paper: 0
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.59
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 2.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Akazte Domain Security
  slug: akazte-domain-security
  summary_line: TLSv1.3 · DMARC
slug: akazte
tags:
- Company
- Payments
- Invoicing
- Saudi Arabia
- Tax Compliance
---
