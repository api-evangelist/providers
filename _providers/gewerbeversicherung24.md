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
  href: https://artifacts.apis.io/gewerbeversicherung24/hosts/gewerbeversicherung24-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gewerbeversicherung24-hosts.yml
- group: other
  href: https://artifacts.apis.io/gewerbeversicherung24/vendors/gewerbeversicherung24-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gewerbeversicherung24-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gewerbeversicherung24/security/gewerbeversicherung24-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gewerbeversicherung24-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/gewerbeversicherung24
coverage:
  checked: '2026-12-02'
  detail: No official company website or developer portal was found; only generic insurance comparison sites were reachable.
  evidence:
  - status: 200
    url: https://www.gewerbeversicherung.de/
  reason: not-a-software-company
  state: none
created: '2026-12-02'
description: Gewerbeversicherung24 is listed in the API Evangelist secondary‑market harvest as a German business‑insurance provider. No dedicated corporate website could be identified; attempts to locate a domain specific to the company resolved to generic insurance comparison portals rather than an official site. Consequently, the provider’s online presence appears limited to listings on third‑party aggregation services, and no direct documentation, developer portal, or API reference was found. This entry therefore records the minimal verified information about the company’s existence and its lack of publicly accessible API resources.
layout: provider
modified: '2026-12-02'
name: Gewerbeversicherung24
nav: Providers
network: true
overview: Gewerbeversicherung24 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Business, and Germany.
random_paper: 20
score:
  band: minimal
  composite: 1.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.38
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 1.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gewerbeversicherung24/gewerbeversicherung24-2026-12-08T212248.png
security:
- kind: domain-security
  name: Gewerbeversicherung24 Domain Security
  slug: gewerbeversicherung24-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gewerbeversicherung24
tags:
- Company
- Insurance
- Business
- Germany
website: https://equityzen.com/company/gewerbeversicherung24
---
