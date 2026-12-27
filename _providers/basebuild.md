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
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://basebuild.com/blog/
- group: auth
  href: https://artifacts.apis.io/basebuild/security/basebuild-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/basebuild-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://basebuild.com
- group: start
  title: ''
  type: SignUp
  url: https://basebuild.com/login
- group: start
  title: ''
  type: Login
  url: https://basebuild.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://basebuild.com/terms-and-conditions/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://basebuild.com/terms-and-conditions/privacy-policy
created: '2026-07-17'
description: Basebuild Labs, Inc. builds Beams, an AI project manager for construction and real estate teams. The product automatically transcribes project meetings, tracks decisions and action items, and assembles a searchable knowledge base from those discussions, capturing information without requiring a bot to join the call. It is aimed at giving construction and real estate project teams real-time visibility and control over teams, projects, budgets, and finances. Basebuild is an early-stage Canaan Partners portfolio company based in Santa Monica, California, and this API Evangelist profile tracks its public-facing surface. As of this enrichment pass the company publishes a marketing site and a product login only, with no public API, developer portal, OpenAPI definition, or documentation surface to catalog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/basebuild.png
layout: provider
mcp_servers:
- description: Remote MCP server at basebuild.com over HTTP.
  name: Basebuild MCP Server
  slug: basebuild
modified: '2026-10-06'
name: Basebuild
nav: Providers
network: true
overview: 'Basebuild is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Real Estate, Artificial Intelligence, and Project Management.


  Basebuild''s developer surface includes engineering blog, signup flow, and 5 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.26
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/basebuild/basebuild-2026-07-25T202418.png
security:
- kind: domain-security
  name: Basebuild Domain Security
  slug: basebuild-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: basebuild
tags:
- Company
- Construction
- Real Estate
- Artificial Intelligence
- Project Management
- Productivity
- Meetings
- Knowledge Base
website: https://basebuild.com
---
