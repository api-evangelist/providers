---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
  score: 12.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://heyhyper.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/hyper-4/plans/hyper-4-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hyper-4-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://heyhyper.ai/blog/
- group: auth
  href: https://artifacts.apis.io/hyper-4/security/hyper-4-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyper-4-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heyhyper.ai
created: '2026-07-17'
description: Hyper (heyhyper.ai) is a Y Combinator-backed startup building "the self-driving company brain" — a knowledge-management platform that assembles a centralized, self-maintaining knowledge graph from a team's emails, Slack, GitHub, calendars, and other work sources, then feeds that context back into AI agents and tools so they act with accurate company memory and require fewer repeated corrections. Founded in 2026 by Shalin Shah and Kanyes Thaker and based in San Francisco, the company was surfaced as a Y Combinator portfolio company and added to the API Evangelist network as an enrichment lead. As of this profile Hyper is very early-stage, publishing only a marketing landing page at heyhyper.ai with no public developer portal, API reference, SDKs, or machine-readable API surface yet available; this record captures verified company identity and will be re-enriched as a developer platform is published.
image: https://heyhyper.ai/hyper-app-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.heyhyper.ai over HTTP.
  name: Hyper 4 MCP Server
  slug: hyper-4
modified: '2026-10-06'
name: Hyper 4
nav: Providers
network: true
overview: 'Hyper 4 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Knowledge Management, and Knowledge Graph.


  Hyper 4''s developer surface includes pricing, engineering blog, and 3 more developer resources.'
plans:
- name: Hyper 4 Plans Pricing
  plan_count: 5
  slug: hyper-4-plans-pricing
random_paper: 9
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 13.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.1
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/hyper-4/hyper-4-2026-07-25T221845.png
security:
- kind: domain-security
  name: Hyper 4 Domain Security
  slug: hyper-4-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hyper-4
tags:
- Company
- Artificial Intelligence
- AI Agents
- Knowledge Management
- Knowledge Graph
- Memory
- Developer Tools
- Y Combinator
website: https://heyhyper.ai
---
