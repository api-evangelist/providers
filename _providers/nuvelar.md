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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/nuvelar/security/nuvelar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuvelar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nuvelar.com
- group: start
  title: ''
  type: Login
  url: https://www.nuvelar.com/public/login
- group: agent
  href: https://artifacts.apis.io/nuvelar/well-known/nuvelar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nuvelar-well-known.yml
- group: agent
  href: https://artifacts.apis.io/nuvelar/llms/nuvelar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nuvelar-llms.txt
created: '2026-07-17'
description: Nuvelar is an Argentine technology solutions firm founded in 2014 that designs and builds digital experiences across consulting, hardware, software, and design. Its flagship product, Nuvelar Display, is a cloud platform for creating, distributing, and managing digital-signage content networks with content scheduling, player monitoring, dynamic templates, multi-format support, and social/weather/RSS integrations. Beyond the platform, Nuvelar builds custom interactive installations — videowalls, interactive tables, and branded experiential systems for clients such as Adidas. It was surfaced as a 500 Global portfolio company and added to the API Evangelist network. As of the latest enrichment pass Nuvelar publishes no public API, developer portal, SDK, or specification.
image: https://nuvelar.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.nuvelar.com over HTTP.
  name: Nuvelar MCP Server
  slug: nuvelar
modified: '2026-07-20'
name: Nuvelar
nav: Providers
network: true
overview: Nuvelar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Signage, Digital Experience, Software Development, and Consulting.
random_paper: 5
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.18
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 6.2
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/nuvelar/nuvelar-2026-08-07T185801.png
security:
- kind: domain-security
  name: Nuvelar Domain Security
  slug: nuvelar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nuvelar
tags:
- Company
- Digital Signage
- Digital Experience
- Software Development
- Consulting
- Interactive Displays
- Argentina
website: https://nuvelar.com
---
