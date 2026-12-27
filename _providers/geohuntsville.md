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
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API information not publicly documented
  name: GEOHuntsville API
  slug: geohuntsville-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/geohuntsville/llms/geohuntsville-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geohuntsville-llms.txt
- group: other
  href: https://artifacts.apis.io/geohuntsville/hosts/geohuntsville-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geohuntsville-hosts.yml
- group: other
  href: https://artifacts.apis.io/geohuntsville/vendors/geohuntsville-vendors.yml
  title: ''
  type: Vendors
  url: vendors/geohuntsville-vendors.yml
- group: auth
  href: https://artifacts.apis.io/geohuntsville/security/geohuntsville-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geohuntsville-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.geohuntsville.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.geohuntsville.org/about
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.geohuntsville.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.geohuntsville.org/conference
coverage:
  checked: '2026-10-26'
  detail: The provider's website returns HTML without machine‑readable API specifications or documentation pages.
  evidence:
  - status: 200
    url: https://www.geohuntsville.org/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-26'
description: GEOHuntsville is a nonprofit organization based in Huntsville, Alabama, dedicated to advancing geospatial innovation, workforce development, and practical solutions for the community and nation. Founded in 2012 as part of the Exemplar City initiative, it unites government, industry, and academia to foster collaboration, education, and economic growth through geospatial technologies, supporting initiatives like the Blueprint for Safety and hosting events such as the GEOHuntsville Summit.
image: https://static.wixstatic.com/media/ebdde2_4a8ce921ed59402e898e4ab645c091d2%7Emv2.png/v1/fit/w_2500,h_1330,al_c/ebdde2_4a8ce921ed59402e898e4ab645c091d2%7Emv2.png
layout: provider
modified: '2026-10-26'
name: GEOHuntsville
nav: Providers
network: true
overview: 'GEOHuntsville is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Geospatial, Non-Profit, Community, and Innovation.


  GEOHuntsville''s developer surface includes documentation, getting-started guide, and 6 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 12.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.37
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 0.0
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
  previous_composite: 10.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/geohuntsville/geohuntsville-2026-11-03T132609.png
security:
- kind: domain-security
  name: GEOHuntsville Domain Security
  slug: geohuntsville-domain-security
  summary_line: TLSv1.3 · HSTS
slug: geohuntsville
tags:
- Company
- Geospatial
- Non-Profit
- Community
- Innovation
website: https://www.geohuntsville.org/
---
