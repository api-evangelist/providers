---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AgentMuxer (retired) was a single HTTP endpoint, POST /v1/run on https://api.agentmuxer.com, plus a remote MCP server at https://mcp.agentmuxer.com/mcp, a TypeScript SDK (@agentmuxer/sdk) and a CLI. A
  name: AgentMuxer API
  slug: agentmuxer-api
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/amorphic-labs/cli/amorphic-labs-cli.yml
  title: ''
  type: CLI
  url: cli/amorphic-labs-cli.yml
- group: operate
  href: https://artifacts.apis.io/amorphic-labs/changelog/amorphic-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amorphic-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/amorphic-labs/conventions/amorphic-labs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amorphic-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/amorphic-labs/conventions/amorphic-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amorphic-labs-conventions.yml
- group: auth
  href: https://artifacts.apis.io/amorphic-labs/authentication/amorphic-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amorphic-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/amorphic-labs/lifecycle/amorphic-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amorphic-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amorphic-labs/errors/amorphic-labs-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/amorphic-labs-error-codes.yml
- group: design
  href: https://artifacts.apis.io/amorphic-labs/conformance/amorphic-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amorphic-labs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amorphic-labs/mcp/amorphic-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amorphic-labs-mcp.yml
- group: other
  href: https://artifacts.apis.io/amorphic-labs/hosts/amorphic-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amorphic-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/amorphic-labs/integrations/amorphic-labs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amorphic-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amorphic-labs/vendors/amorphic-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amorphic-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/amorphic-labs/packages/amorphic-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/amorphic-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/amorphic-labs/packages/amorphic-labs-packages.yml
  title: ''
  type: Packages
  url: packages/amorphic-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/amorphic-labs/security/amorphic-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amorphic-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amorphiclabs.com/
- group: company
  title: ''
  type: ProductWebsite
  url: https://www.agentmuxer.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amorphic-labs/
- group: other
  title: ''
  type: X
  url: https://x.com/amorphiclabs
- group: other
  title: ''
  type: Email
  url: mailto:founders@amorphiclabs.com
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/amorphic-labs
created: '2026-12-09'
description: 'Amorphic Labs is a San Francisco company, backed by Y Combinator (Summer 2026 batch), that is building software commerce infrastructure for AI agents. Its product AgentMuxer was pitched as "OpenRouter for agent tools": a single MCP connection and one prepaid balance through which agents find, pay for and call third-party APIs such as web search, scraping, extraction and enrichment, with each request routed to the provider that benchmarks best and failing over to the next when one fails. As of December 2026 the AgentMuxer homepage says the product is retired and is kept only as an archive. The legal entity named in the AgentMuxer footer is Varmorphic, Inc.'
image: https://bookface-images.s3.amazonaws.com/small_logos/d15b721a8d0e299e74b3561f196bb056b93f1fd9.png
layout: provider
mcp_servers:
- description: AgentMuxer's hosted MCP server, as documented in the Mintlify docs source in the amorphic-labs/docs GitHub repository. Through one connection and a prepaid balance it let agents search, inspect, pay f
  name: AgentMuxer MCP server
  slug: agentmuxer-mcp-server
modified: '2026-12-09'
name: Amorphic Labs
nav: Providers
network: true
overview: 'Amorphic Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Agent Tools, MCP, and Marketplace.


  Amorphic Labs'' developer surface includes CLI, changelog, authentication, and 18 more developer resources.'
plans:
- name: Amorphic Labs Plans Pricing
  plan_count: 0
  slug: amorphic-labs-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Amorphic Labs Rate Limits
  slug: amorphic-labs-rate-limits
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 18.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 68.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Amorphic Labs Authentication
  slug: amorphic-labs-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Amorphic Labs Domain Security
  slug: amorphic-labs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: amorphic-labs
tags:
- Company
- AI Agents
- Agent Tools
- MCP
- Marketplace
- API Routing
- Y Combinator
website: https://www.amorphiclabs.com/
---
