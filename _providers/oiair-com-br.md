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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for OiAir platform providing access to activity listings and organization data.
  name: OiAir API
  slug: oiair-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/oiair-com-br/llms/oiair-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oiair-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/oiair-com-br/mcp/oiair-com-br-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oiair-com-br-mcp.yml
- group: other
  href: https://artifacts.apis.io/oiair-com-br/hosts/oiair-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oiair-com-br-hosts.yml
- group: auth
  href: https://artifacts.apis.io/oiair-com-br/security/oiair-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oiair-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oiair.com.br/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://oiair.com.br/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://oiair.com.br/developers/api/
- group: docs
  title: ''
  type: APIReference
  url: https://oiair.com.br/api/v1/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oiair.com.br/privacidade/
coverage:
  checked: '2026-11-19'
  detail: Developer portal and documentation pages exist but no OpenAPI or other machine-readable contract was found.
  evidence:
  - status: 404
    url: https://dev.oiair.com.br/api/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: OiAir is a Brazilian marketplace that aggregates children’s activities across the country, including sports, arts, music, science, languages and more. It connects families with organizations offering classes and events, providing detailed information such as age groups, schedules, costs and free trial options, aiming to simplify discovery and enrollment for parents. The platform sources data from open repositories, verifies and translates it, presenting a clear catalog for easy comparison and selection. OiAir continuously expands its catalog nationwide, fostering child development through diverse opportunities.
layout: provider
mcp_servers:
- description: Remote MCP server at oiair.com.br.
  name: OiAir MCP Server
  slug: oiair-com-br-mcp-yml
modified: '2026-11-19'
name: OiAir
nav: Providers
network: true
overview: 'OiAir is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  OiAir''s developer surface includes documentation, API reference, and 7 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 12.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OiAir Domain Security
  slug: oiair-com-br-domain-security
  summary_line: TLSv1.3 · DMARC
slug: oiair-com-br
tags:
- Company
website: https://oiair.com.br/
---
