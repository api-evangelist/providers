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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/jamble/well-known/jamble-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jamble-well-known.yml
- group: other
  href: https://artifacts.apis.io/jamble/hosts/jamble-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jamble-hosts.yml
- group: other
  href: https://artifacts.apis.io/jamble/vendors/jamble-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jamble-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jamble/security/jamble-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jamble-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jamble.com/
coverage:
  checked: '2026-12-17'
  detail: No public developer documentation or API specification discovered; attempts to fetch OpenAPI files returned 403/404.
  evidence:
  - status: 403
    url: https://api.jamble.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: 'Jamble is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by y-combinator) and added to the network as a stub for full-pipeline profiling.'
image: https://www.jamble.com/images/og/website-banner.png
layout: provider
modified: '2026-12-17'
name: Jamble
nav: Providers
network: true
overview: Jamble is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Live Shopping, Collectibles, E-Commerce, and Brazil.
random_paper: 19
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.91
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 2.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Jamble Domain Security
  slug: jamble-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jamble
tags:
- Marketplace
- Live Shopping
- Collectibles
- E-Commerce
- Brazil
website: https://www.jamble.com/
---
