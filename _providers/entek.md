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
  href: https://artifacts.apis.io/entek/hosts/entek-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entek-hosts.yml
- group: other
  href: https://artifacts.apis.io/entek/vendors/entek-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entek-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://entek.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://entek.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://entek.com/news/category/news/
- group: other
  title: ''
  type: Leadership
  url: https://entek.com/leadership/
- group: auth
  href: https://artifacts.apis.io/entek/security/entek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entek-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entek.com
coverage:
  checked: '2026-12-13'
  detail: Entek provides no public API documentation or machine‑readable contracts.
  evidence:
  - status: 0
    url: https://api.entek.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: Entek International is a Lebanon‑based manufacturer of advanced battery separators and extrusion solutions. The company produces absorptive glass mat (AGM) and ultrahigh‑molecular‑weight polyethylene (UHMWPE) separators for lead‑acid, lithium‑ion, and hybrid battery technologies. Entek serves automotive, industrial, and stationary energy storage markets, emphasizing high performance, safety, and environmental compliance. The firm also offers twin‑screw extruders and material‑handling equipment for battery component production.
layout: provider
modified: '2026-12-13'
name: Entek International
nav: Providers
network: true
overview: Entek International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Battery, Manufacturing, Energy Storage, and Extrusion.
random_paper: 15
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 13.2
      score: 8.6
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.53
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - lebanon
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Entek International Domain Security
  slug: entek-domain-security
  summary_line: TLSv1.3 · DMARC
slug: entek
tags:
- Company
- Battery
- Manufacturing
- Energy Storage
- Extrusion
website: https://entek.com
---
