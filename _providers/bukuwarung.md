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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/bukuwarung/security/bukuwarung-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bukuwarung-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/bukuwarung/hosts/bukuwarung-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bukuwarung-hosts.yml
- group: other
  href: https://artifacts.apis.io/bukuwarung/vendors/bukuwarung-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bukuwarung-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bukuwarung/security/bukuwarung-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bukuwarung-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bukuwarung/security/bukuwarung-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bukuwarung-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bukuwarung.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.bukuwarung.com
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: BukuWarung is an Indonesian fintech platform offering digital transaction solutions such as EDC machines, mini ATMs, and a mobile app for small and medium businesses. It enables agents to provide payment services, cash withdrawals, and other financial operations, aiming to simplify cash flow for merchants and empower financial inclusion across Indonesia.
image: https://www.bukuwarung.com/wp-content/uploads/2022/07/homeicon-1.png
layout: provider
modified: '2026-12-13'
name: BukuWarung
nav: Providers
network: true
overview: BukuWarung is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Indonesia, EDC, and MiniATM.
random_paper: 19
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 19.5
      score: 12.7
      weight: 0.15
    base: 6.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.04
  coverage:
    artifact_dirs: 6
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
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 5.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BukuWarung Domain Security
  slug: bukuwarung-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: BukuWarung Vulnerability Disclosure
  slug: bukuwarung-vulnerability-disclosure
  summary_line: no policy recorded
slug: bukuwarung
tags:
- Fintech
- Payments
- Indonesia
- EDC
- MiniATM
website: https://www.bukuwarung.com
---
