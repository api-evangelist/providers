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
- description: No public developer program or API documentation was found on the company's website.
  name: Reliance Industries API
  slug: reliance-industries-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ril/hosts/ril-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ril-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ril/security/ril-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ril-domain-security.yml
coverage:
  checked: '2026-11-30'
  detail: The company's website provides no developer portal or public API documentation.
  evidence:
  - status: 200
    url: https://www.ril.com
  reason: no-developer-program
  state: none
created: '2026-11-30'
description: Reliance Industries Limited (RIL) is a Fortune‑500 Indian conglomerate with businesses spanning energy, petrochemicals, retail, telecommunications, digital services and new energy. It operates the world’s largest refining complex, manufactures a broad range of chemicals and polymers, runs a nationwide retail network, and invests heavily in telecom infrastructure and emerging technologies. RIL is publicly listed and drives significant economic activity across India and globally.
layout: provider
modified: '2026-11-30'
name: Reliance Industries Limited
nav: Providers
network: true
overview: Reliance Industries Limited is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Petrochemicals, Telecommunications, and Retail.
random_paper: 7
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.4
      score: 1.9
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.59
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
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reliance Industries Limited Domain Security
  slug: ril-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ril
tags:
- Company
- Energy
- Petrochemicals
- Telecommunications
- Retail
- Digital Services
---
