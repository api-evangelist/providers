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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/el-vinculo/llms/el-vinculo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/el-vinculo-llms.txt
- group: agent
  href: https://artifacts.apis.io/el-vinculo/mcp/el-vinculo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/el-vinculo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/el-vinculo/well-known/el-vinculo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/el-vinculo-well-known.yml
- group: other
  href: https://artifacts.apis.io/el-vinculo/hosts/el-vinculo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/el-vinculo-hosts.yml
- group: auth
  href: https://artifacts.apis.io/el-vinculo/security/el-vinculo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/el-vinculo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://el-vinculo.com
- group: docs
  title: ''
  type: Documentation
  url: https://el-vinculo.com/mcp
- group: company
  title: ''
  type: Blog
  url: https://el-vinculo.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://el-vinculo.com/precios
- group: commercial
  title: ''
  type: TermsOfService
  url: https://el-vinculo.com/aviso-legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://el-vinculo.com/politica-de-privacidad
- group: operate
  title: ''
  type: Support
  url: https://el-vinculo.com/contacto
coverage:
  checked: '2026-11-25'
  detail: The provider's documentation is HTML pages without any publicly accessible OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://el-vinculo.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: El Vínculo is a Spanish platform that uses AI to search and alert public procurement opportunities across Spain and more than 30 other countries. It offers a searchable database of tenders, awards, buyers and suppliers, with tools for saved searches, alerts, and account management. The service provides a Model Context Protocol (MCP) server for AI assistants to access procurement data via OAuth 2.1 or API keys, supporting both public data access and user‑specific account features.
layout: provider
mcp_servers:
- description: Remote MCP server at el-vinculo.com requiring OAuth.
  name: El Vínculo MCP Server
  slug: el-vinculo-mcp-yml
modified: '2026-11-25'
name: El Vínculo
nav: Providers
network: true
overview: 'El Vínculo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  El Vínculo''s developer surface includes documentation, engineering blog, pricing, support, and 8 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 46.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: El Vínculo Domain Security
  slug: el-vinculo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: el-vinculo
tags:
- Company
website: https://el-vinculo.com
---
