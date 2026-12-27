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
  href: https://artifacts.apis.io/jiulinglithiumindustry/hosts/jiulinglithiumindustry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jiulinglithiumindustry-hosts.yml
- group: other
  href: https://artifacts.apis.io/jiulinglithiumindustry/vendors/jiulinglithiumindustry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jiulinglithiumindustry-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jiulinglithiumindustry/security/jiulinglithiumindustry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jiulinglithiumindustry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/jiulinglithiumindustry
coverage:
  checked: '2026-12-04'
  detail: The provider appears only in a trading venue listing with no public API documentation or developer portal.
  evidence:
  - status: 403
    url: https://equityzen.com/company/jiulinglithiumindustry
  reason: no-developer-program
  state: none
created: '2026-12-04'
description: Jiulinglithiumindustry is a lithium industry company based in China, involved in the extraction, processing, and distribution of lithium resources. The company focuses on sustainable mining practices and aims to support the growing demand for lithium in battery manufacturing and renewable energy storage solutions. Further details about its operations, product lines, and corporate structure are currently limited, pending additional public disclosures and documentation.
layout: provider
modified: '2026-12-04'
name: Jiulinglithiumindustry
nav: Providers
network: true
overview: Jiulinglithiumindustry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lithium, Mining, Energy, and China.
random_paper: 16
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jiulinglithiumindustry/jiulinglithiumindustry-2026-12-08T221846.png
security:
- kind: domain-security
  name: Jiulinglithiumindustry Domain Security
  slug: jiulinglithiumindustry-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jiulinglithiumindustry
tags:
- Company
- Lithium
- Mining
- Energy
- China
website: https://equityzen.com/company/jiulinglithiumindustry
---
