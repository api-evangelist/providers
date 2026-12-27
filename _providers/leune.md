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
  href: https://artifacts.apis.io/leune/hosts/leune-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leune-hosts.yml
- group: other
  href: https://artifacts.apis.io/leune/vendors/leune-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leune-vendors.yml
- group: auth
  href: https://artifacts.apis.io/leune/security/leune-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leune-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-05'
  detail: The LEUNE website provides only marketing content and no developer documentation or API endpoints.
  evidence:
  - status: 200
    url: https://www.leune.com
  reason: not-a-software-company
  state: none
created: '2026-12-05'
description: LEUNE is a privately held company operating in the cannabis lifestyle sector, offering high‑quality products designed for both seasoned consumers and newcomers. The brand emphasizes natural ingredients, sustainable sourcing, and a modern aesthetic aimed at the 3.0 cannabis market. While detailed public information is limited, LEUNE positions itself as an innovative player within the California‑based market, focusing on brand experience and community engagement.
layout: provider
modified: '2026-12-05'
name: LEUNE
nav: Providers
network: true
overview: LEUNE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cannabis, Lifestyle, California, and Private.
random_paper: 17
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.69
  coverage:
    artifact_dirs: 7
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
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leune/leune-2026-12-08T224505.png
security:
- kind: domain-security
  name: LEUNE Domain Security
  slug: leune-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leune
tags:
- Company
- Cannabis
- Lifestyle
- California
- Private
website: https://www.nasdaqprivatemarket.com/
---
