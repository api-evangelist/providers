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
  type: Blog
  url: https://madebythomas.ai/blog/
- group: auth
  href: https://artifacts.apis.io/thomas/security/thomas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thomas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://madebythomas.ai
- group: other
  title: ''
  type: CompanyProfile
  url: https://www.ycombinator.com/companies/thomas
created: '2026-07-17'
description: 'Thomas is a Y Combinator-backed startup (Spring 2026 batch) based in San Francisco, building what it describes as the world''s first AI founder: an autonomous AI agent that starts, runs, and grows its own companies on the internet end to end. Founded by Thomas Cloarec (the company was formerly named HireThomas, Inc. / MadeByThomas), it operates a public marketing site at madebythomas.ai. As of this profile the company publishes no public developer API, OpenAPI definition, SDKs, CLI, or developer documentation; the site is a single-page marketing application and its internal /api/ and /events/ routes are explicitly disallowed to crawlers via robots.txt.'
image: https://madebythomas.ai/og-image-v3.png
layout: provider
modified: '2026-10-06'
name: Thomas
nav: Providers
network: true
overview: 'Thomas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Autonomous Agents, and B2B.


  Thomas'' developer surface includes engineering blog and 3 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.33
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thomas/thomas-2026-09-02T163550.png
security:
- kind: domain-security
  name: Thomas Domain Security
  slug: thomas-domain-security
  summary_line: TLSv1.3 · HSTS
slug: thomas
tags:
- Company
- Artificial Intelligence
- AI Agents
- Autonomous Agents
- B2B
- Y Combinator
website: https://madebythomas.ai
---
