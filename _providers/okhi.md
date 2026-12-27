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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for address verification, certificates and opt-out operations as documented
  name: OkHi API
  slug: okhi-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/okhi/well-known/okhi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/okhi-well-known.yml
- group: other
  href: https://artifacts.apis.io/okhi/hosts/okhi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/okhi-hosts.yml
- group: auth
  href: https://artifacts.apis.io/okhi/security/okhi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/okhi-domain-security.yml
coverage:
  checked: '2026-11-30'
  detail: Documentation is provided as markdown pages without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.okhi.com/latest/api-reference/verifications.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: OkHi provides AI‑powered address verification and smart addressing solutions for emerging markets, enabling businesses, banks and financial services to collect, verify and validate customer addresses in real‑time. Their platform reduces fraud, lowers verification costs and improves loan recovery, helping companies acquire and retain customers while complying with regulatory requirements.
layout: provider
modified: '2026-11-30'
name: OkHi
nav: Providers
network: true
overview: OkHi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Address Verification, Fintech, Artificial Intelligence, and Emerging Markets.
random_paper: 27
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.25
  coverage:
    artifact_dirs: 8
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
  previous_composite: 3.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: OkHi Domain Security
  slug: okhi-domain-security
  summary_line: TLSv1.3 · HSTS
slug: okhi
tags:
- Company
- Address Verification
- Fintech
- Artificial Intelligence
- Emerging Markets
---
