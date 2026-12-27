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
- description: PolyCharge provides API access to its NanoLam technology products and specifications.
  name: PolyCharge API
  slug: polycharge-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/polycharge/conformance/polycharge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/polycharge-conformance.yml
- group: other
  href: https://artifacts.apis.io/polycharge/hosts/polycharge-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/polycharge-hosts.yml
- group: other
  href: https://artifacts.apis.io/polycharge/vendors/polycharge-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/polycharge-vendors.yml
- group: auth
  href: https://artifacts.apis.io/polycharge/security/polycharge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polycharge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.polycharge.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.polycharge.com/technology
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.polycharge.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.polycharge.com/terms
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.polycharge.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: PolyCharge is a technology company specializing in advanced NanoLam™ capacitor technology for power electronics. Their self‑healing capacitors offer high energy density, extreme temperature operation, low inductance, and radiation hardness, targeting automotive, aerospace, defense, industrial, and medical applications. The company provides custom‑built capacitor solutions, DC link products, and engineering support to enable high‑performance, reliable power systems.
layout: provider
modified: '2026-12-19'
name: PolyCharge
nav: Providers
network: true
overview: 'PolyCharge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Capacitors, Power Electronics, and Automotive.


  PolyCharge''s developer surface includes documentation and 7 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 13.2
      score: 12.0
      weight: 0.15
    base: 12.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.62
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PolyCharge Domain Security
  slug: polycharge-domain-security
  summary_line: TLSv1.3 · HSTS
slug: polycharge
tags:
- Company
- Energy
- Capacitors
- Power Electronics
- Automotive
website: https://www.polycharge.com/
---
