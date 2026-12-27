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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/orchestra/security/orchestra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orchestra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orchestra.bio
- group: company
  title: ''
  type: Blog
  url: https://orchestra.bio/blog
- group: operate
  title: ''
  type: Support
  url: https://orchestra.bio/contact
created: '2026-07-17'
description: Orchestra is an agentic operations platform for drug development and life sciences R&D organizations. The software helps biotech and pharmaceutical teams unify planning, automate operations, and reduce the risks that derail breakthrough science by creating centralized roadmaps across leadership, programs, and scientific groups, applying AI agents to operational automation, and delivering data-driven decision support across scenarios, planning, and CRO management. Orchestra is a portfolio company of 8vc and is tracked in the API Evangelist network as a company profile. As of this enrichment pass the company operates a marketing and product site only and publishes no public developer API, OpenAPI specification, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/orchestra.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.orchestra.bio over HTTP.
  name: Orchestra MCP Server
  slug: orchestra
modified: '2026-07-20'
name: Orchestra
nav: Providers
network: true
overview: 'Orchestra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Drug Development, R&D Operations, and Biotechnology.


  Orchestra''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 6.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.03
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 5.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/orchestra/orchestra-2026-08-07T190902.png
security:
- kind: domain-security
  name: Orchestra Domain Security
  slug: orchestra-domain-security
  summary_line: TLSv1.3 · HSTS
slug: orchestra
tags:
- Company
- Life Sciences
- Drug Development
- R&D Operations
- Biotechnology
- Pharmaceuticals
- AI Agents
- Operations Platform
website: https://orchestra.bio
---
