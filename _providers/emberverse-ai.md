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
    agent_card: conformant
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
  score: 10.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for accessing the Emberverse knowledge contract.
  name: Emberverse AI API
  slug: emberverse-ai-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/emberverse-ai/llms/emberverse-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emberverse-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/emberverse-ai/a2a/emberverse-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/emberverse-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/emberverse-ai/mcp/emberverse-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/emberverse-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/emberverse-ai/hosts/emberverse-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emberverse-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/emberverse-ai/vendors/emberverse-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emberverse-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/emberverse-ai/security/emberverse-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emberverse-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emberverse.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://emberverse.ai/explore
coverage:
  checked: '2026-11-06'
  detail: API documentation page returns 404 and only provides llms.txt link without a machine-readable spec.
  evidence:
  - status: 404
    url: https://emberbound.ai/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Emberverse provides a living knowledge graph that interconnects over ten thousand pieces of information across hundreds of principles. The platform enables exploration of a vast network of concepts, offering users a dynamic way to navigate and understand complex relationships within knowledge domains. With a focus on structured, interconnected data, Emberverse aims to empower developers and researchers to build applications that leverage a richly linked knowledge base.
image: https://emberverse.ai/static/img/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at emberverse.ai.
  name: Emberverse MCP Server
  slug: emberverse-ai-mcp-yml
modified: '2026-11-06'
name: Emberverse
nav: Providers
network: true
overview: 'Emberverse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Knowledge Graph, Data Platform, Exploration, and Open Data.


  Emberverse''s developer surface includes getting-started guide and 7 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.67
      facet: regulatory
      mean: 13.3
      score: 2.2
      weight: 0.15
    base: 8.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.33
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
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Emberverse Domain Security
  slug: emberverse-ai-domain-security
  summary_line: TLSv1.3
slug: emberverse-ai
tags:
- Knowledge Graph
- Data Platform
- Exploration
- Open Data
website: https://emberverse.ai/
---
