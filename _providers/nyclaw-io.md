---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: open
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
  score: 12.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote MCP server for LegalAIMCP, the curated directory of legal AI tools and MCP servers that NYClaw.io builds and operates (per legalaimcp.com/llms.txt). It lets MCP clients such as Claude query the
  name: LegalAIMCP Directory MCP Server
  slug: legalaimcp-directory-mcp-server
- description: Free local (stdio) MCP server kits for small businesses, published as the npm package mainstreet-mcp and documented on nyclaw.io/ai-workflows. They check structured records your MCP client supplies an
  name: MainStreet MCP Workflow Kits
  slug: mainstreet-mcp-workflow-kits
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/nyclaw-io/plans/nyclaw-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nyclaw-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nyclaw-io/conventions/nyclaw-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nyclaw-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nyclaw-io/authentication/nyclaw-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nyclaw-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/nyclaw-io/llms/nyclaw-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nyclaw-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/nyclaw-io/llms/nyclaw-io-legalaimcp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nyclaw-io-legalaimcp-llms.txt
- group: agent
  href: https://artifacts.apis.io/nyclaw-io/mcp/nyclaw-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nyclaw-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/nyclaw-io/hosts/nyclaw-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nyclaw-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/nyclaw-io/vendors/nyclaw-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nyclaw-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/nyclaw-io/packages/nyclaw-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nyclaw-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nyclaw-io/packages/nyclaw-io-packages.yml
  title: ''
  type: Packages
  url: packages/nyclaw-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/nyclaw-io/security/nyclaw-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nyclaw-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nyclaw.io/
- group: company
  title: ''
  type: Blog
  url: https://nyclaw.io/blog
- group: operate
  title: ''
  type: Support
  url: https://nyclaw.io/support
- group: commercial
  title: ''
  type: Pricing
  url: https://nyclaw.io/services
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gbrussich52
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nyclaw.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nyclaw.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://nyclaw.io/llms.txt
coverage:
  checked: '2026-12-25'
  detail: NYClaw documents only MCP surfaces (the remote LegalAIMCP server at legalaimcp.com/api/mcp and the stdio mainstreet-mcp npm kits on nyclaw.io/ai-workflows) and publishes no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract on nyclaw.io, legalaimcp.com or its GitHub repos.
  evidence:
  - status: 200
    url: https://nyclaw.io/
  - status: 200
    url: https://nyclaw.io/llms.txt
  - status: 200
    url: https://nyclaw.io/ai-workflows
  - status: 200
    url: https://nyclaw.io/law-firm-workflows
  - status: 200
    url: https://legalaimcp.com/mcp
  - status: 200
    url: https://legalaimcp.com/llms.txt
  - status: 405
    url: https://legalaimcp.com/api/mcp
  - status: 404
    url: https://legalaimcp.com/openapi.json
  - status: 404
    url: https://nyclaw.io/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: 'NYClaw (NYClaw.io) is an AI automation agency that designs and builds custom AI agents and workflow automations for small businesses in Westchester County, NY and New York City. Work is project- or sprint-based: custom agent sprints, connected workflow automation projects, AI marketing systems, and a free fit audit with an optional written automation roadmap. NYClaw also operates LegalAIMCP, a demonstration document-check and workflow-planning tool linked from its law-firm workflows page, and was surfaced to the network through the MCP registry.'
image: https://nyclaw.io/opengraph-image
layout: provider
mcp_servers:
- description: 'NYClaw operates two MCP surfaces: the hosted, read-only LegalAIMCP directory server (Streamable HTTP, no API key) and the mainstreet-mcp npm package of local stdio workflow kits. They are separate ser'
  name: NYClaw MCP servers
  slug: legalaimcp
modified: '2026-12-25'
name: NYClaw
nav: Providers
network: true
overview: 'NYClaw is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Automation, and Workflow Automation.


  NYClaw''s developer surface includes authentication, engineering blog, support, pricing, and 15 more developer resources.'
plans:
- name: NYClaw Plans Pricing
  plan_count: 7
  slug: nyclaw-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: NYClaw Rate Limits
  slug: nyclaw-io-rate-limits
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 24.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.66
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NYClaw Authentication
  slug: nyclaw-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: NYClaw Domain Security
  slug: nyclaw-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nyclaw-io
tags:
- Company
- Artificial Intelligence
- AI Agents
- Automation
- Workflow Automation
- Consulting
- Small Business
- MCP
website: https://nyclaw.io/
---
