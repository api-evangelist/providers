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
- group: agent
  href: https://artifacts.apis.io/livinisto-cz/llms/livinisto-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livinisto-cz-llms.txt
- group: other
  href: https://artifacts.apis.io/livinisto-cz/hosts/livinisto-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livinisto-cz-hosts.yml
- group: other
  href: https://artifacts.apis.io/livinisto-cz/vendors/livinisto-cz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livinisto-cz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/livinisto-cz/security/livinisto-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livinisto-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livinisto.cz/
- group: docs
  title: ''
  type: Documentation
  url: https://www.livinisto.cz/o-nas
- group: operate
  title: ''
  type: Contact
  url: https://www.livinisto.cz/kontakt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.livinisto.cz/ochrana-osobnich-udaju
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.livinisto.cz/obchodni-podminky
coverage:
  checked: '2026-11-17'
  detail: No public developer program or API documentation is available; the /api endpoint returns 404.
  evidence:
  - status: 404
    url: https://www.livinisto.cz/api
  - status: 405
    url: https://www.livinisto.cz/mcp
  reason: no-developer-program
  state: none
created: '2026-11-17'
description: LivinIsto is a Czech real‑estate search platform that aggregates listings from across the country, offering users a single place to find homes, apartments, land and new builds. It provides advanced filtering, price‑per‑square‑meter comparisons and AI‑assisted search to help buyers quickly locate suitable properties without browsing multiple portals.
layout: provider
modified: '2026-11-17'
name: LivinIsto
nav: Providers
network: true
overview: 'LivinIsto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Search, Czech Republic, Property Listings, and Aggregator.


  LivinIsto''s developer surface includes documentation and 8 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 10.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.71
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: LivinIsto Domain Security
  slug: livinisto-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: livinisto-cz
tags:
- Real Estate
- Search
- Czech Republic
- Property Listings
- Aggregator
website: https://livinisto.cz/
---
