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
- group: auth
  href: https://artifacts.apis.io/01-advisors/security/01-advisors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/01-advisors-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://01a.com
- group: company
  title: ''
  type: About
  url: https://01a.com/about
- group: other
  title: ''
  type: Portfolio
  url: https://01a.com/featured
- group: company
  title: ''
  type: Careers
  url: https://jobs.01a.com
created: '2026-07-17'
description: 01 Advisors (01A) is an early-growth venture capital and advisory firm founded in 2018 by former Twitter CEO Dick Costolo and former Twitter COO Adam Bain, with former Facebook Chief Revenue Officer David Fischer as a third general partner. Headquartered in San Francisco with a New York office, the firm positions itself as "venture coaches" that deliberately avoid taking board seats, focusing on Series B companies with product-market fit that need help building professional sales organizations and revenue operations. It manages roughly $920M across multiple funds. Added to the API Evangelist network as a venture-capital portfolio lead surfaced via foundry-group; the firm runs a corporate marketing website (Squarespace) and publishes no public API, developer portal, or machine-readable surface.
image: https://static1.squarespace.com/static/5d7687bc1df12933dc7edbc6/t/6601aefcde16691387cd6fa3/1765839789329/01A_Main_Logo_Black.png?format=1500w
layout: provider
modified: '2026-07-17'
name: 01 Advisors
nav: Providers
network: true
overview: 01 Advisors is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture Capital, Venture Firm, Investor, and Startups.
random_paper: 17
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 4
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.1
  provenance: null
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
screenshot: https://apis.io/screenshots/01-advisors/01-advisors-2026-07-25T181024.png
security:
- kind: domain-security
  name: 01 Advisors Domain Security
  slug: 01-advisors-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 01-advisors
tags:
- Company
- Venture Capital
- Venture Firm
- Investor
- Startups
- Series B
- San Francisco
- New York
- Advisory
website: https://01a.com
---
