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
- group: company
  title: ''
  type: Newsroom
  url: https://www.kinddesigns.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://www.kinddesigns.com/team/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kinddesigns
- group: other
  href: https://artifacts.apis.io/kind-designs/hosts/kind-designs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kind-designs-hosts.yml
- group: auth
  href: https://artifacts.apis.io/kind-designs/security/kind-designs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kind-designs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kinddesigns.com
coverage:
  checked: '2026-12-19'
  detail: Probed https://api.kinddesigns.com/openapi.json and related paths; no machine-readable spec was present.
  evidence:
  - status: DNS error
    url: https://api.kinddesigns.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Kind Designs is a Miami‑based coastal construction company that specializes in 3D‑printed Living Seawalls™, Living Seawall Tiles™, and Living Shorelines. Their innovative approach combines advanced additive manufacturing with marine engineering to create cost‑effective, environmentally friendly seawall solutions that protect shorelines from erosion and rising sea levels. The company offers custom projects, performance testing, ecological monitoring, and wave‑absorption testing, serving municipalities, developers, and private owners seeking resilient coastal infrastructure.
image: https://www.kinddesigns.com/wp-content/uploads/2026/01/what-we-do.webp
layout: provider
modified: '2026-12-05'
name: Kind Designs
nav: Providers
network: true
overview: Kind Designs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, 3D Printing, Coastal Engineering, and Environmental.
random_paper: 16
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.87
  coverage:
    artifact_dirs: 8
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
    discoverability: 51.8
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kind-designs/kind-designs-2026-12-08T222809.png
security:
- kind: domain-security
  name: Kind Designs Domain Security
  slug: kind-designs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kind-designs
tags:
- Company
- Construction
- 3D Printing
- Coastal Engineering
- Environmental
website: https://kinddesigns.com
---
