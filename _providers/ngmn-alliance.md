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
- description: API documentation not publicly available; the portal requires login.
  name: NGMN API
  slug: ngmn-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ngmn-alliance/hosts/ngmn-alliance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ngmn-alliance-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ngmn-alliance/security/ngmn-alliance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ngmn-alliance-domain-security.yml
coverage:
  checked: '2026-11-30'
  detail: Developer portal requires JavaScript and login, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://portal.ngmn.org
  reason: partner-login
  state: gated
created: '2026-11-30'
description: NGMN Alliance is a non‑profit industry association based in Düsseldorf, Germany, dedicated to advancing mobile network technologies and fostering collaboration among operators, vendors, and academia. The alliance focuses on 5G, 6G, open RAN, and future connectivity standards, providing a platform for joint research, policy development, and knowledge sharing across the global telecom ecosystem.
layout: provider
modified: '2026-11-30'
name: NGMN Alliance
nav: Providers
network: true
overview: NGMN Alliance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Non-Profit, Mobile Network, and Standards.
random_paper: 22
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.63
      facet: regulatory
      mean: 20.4
      score: 2.9
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.74
  coverage:
    artifact_dirs: 5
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
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 2.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NGMN Alliance Domain Security
  slug: ngmn-alliance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ngmn-alliance
tags:
- Company
- Telecommunications
- Non-Profit
- Mobile Network
- Standards
---
