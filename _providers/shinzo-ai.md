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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Shinzo Agentic Access
  operation_count: 20
  slug: shinzo-ai-agentic-access
  summary_line: 20 operations · 10 acting
api_count: 1
apis:
- description: Remote MCP server for deploying and managing Shinzo AI agents, schedules, triggers, files, channels and MCP server registrations from any MCP client.
  name: Shinzo MCP Server
  slug: shinzo-mcp-server
- baseURL: https://api.app.shinzo.ai
  baseurl_source: declared
  description: AI agent deployment and management
  name: Shinzo Agents API
  slug: shinzo-ai-agents-api
- baseURL: https://api.app.shinzo.ai
  baseurl_source: declared
  description: User authentication and account management
  name: Shinzo Authentication API
  slug: shinzo-ai-authentication-api
- baseURL: https://api.app.shinzo.ai
  baseurl_source: declared
  description: Health and status endpoints
  name: Shinzo General API
  slug: shinzo-ai-general-api
- baseURL: https://api.app.shinzo.ai
  baseurl_source: declared
  description: AI provider credential management
  name: Shinzo Provider Keys API
  slug: shinzo-ai-provider-keys-api
- baseURL: https://api.app.shinzo.ai
  baseurl_source: declared
  description: AI model proxy and session analytics
  name: Shinzo Spotlight API
  slug: shinzo-ai-spotlight-api
- baseURL: https://api.app.shinzo.ai
  baseurl_source: declared
  description: OpenTelemetry data ingestion and retrieval
  name: Shinzo Telemetry API
  slug: shinzo-ai-telemetry-api
- baseURL: https://api.app.shinzo.ai
  baseurl_source: declared
  description: Ingest tokens and platform API keys
  name: Shinzo Tokens API
  slug: shinzo-ai-tokens-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/shinzo-ai/agentic-access/shinzo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shinzo-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/shinzo-ai/rules/shinzo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/shinzo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/shinzo-ai/json-ld/shinzo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shinzo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/shinzo-ai/vocabulary/shinzo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shinzo-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shinzo-ai/data-model/shinzo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shinzo-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/shinzo-ai/errors/shinzo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shinzo-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shinzo-ai/conformance/shinzo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shinzo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shinzo-ai/llms/shinzo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shinzo-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/shinzo-ai/a2a/shinzo-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/shinzo-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/shinzo-ai/mcp/shinzo-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/shinzo-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/shinzo-ai/mcp/shinzo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shinzo-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/shinzo-ai/hosts/shinzo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shinzo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/shinzo-ai/vendors/shinzo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shinzo-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/shinzo-ai/packages/shinzo-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/shinzo-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/shinzo-ai/packages/shinzo-ai-packages.yml
  title: ''
  type: Packages
  url: packages/shinzo-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/shinzo-ai/authentication/shinzo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shinzo-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://shinzo.ai
- group: auth
  href: https://artifacts.apis.io/shinzo-ai/security/shinzo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shinzo-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shinzo.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shinzo.ai/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shinzo.ai/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shinzo-labs
created: '2026-12-09'
description: 'Shinzo (Shinzo Labs) is an observability and agent platform for Model Context Protocol developers: SDKs that instrument MCP servers with OpenTelemetry telemetry, a Spotlight model proxy with session analytics, hosted AI agents with schedules, triggers and channel integrations, and a remote MCP server for managing it all.'
json_schemas:
- name: Agent
  property_count: 8
  slug: shinzo-ai-agent
- name: IngestToken
  property_count: 4
  slug: shinzo-ai-ingest-token
- name: PlatformApiKey
  property_count: 6
  slug: shinzo-ai-platform-api-key
- name: ProviderKey
  property_count: 5
  slug: shinzo-ai-provider-key
- name: Session
  property_count: 6
  slug: shinzo-ai-session
- name: Task
  property_count: 4
  slug: shinzo-ai-task
jsonld:
- class_count: 8
  name: Shinzo Ai Context
  property_count: 24
  slug: shinzo-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.app.shinzo.ai requiring an API key; 63 tools listed.
  name: Shinzo MCP Server
  slug: shinzo-mcp-server
modified: '2026-12-09'
name: Shinzo
nav: Providers
network: true
overview: 'Shinzo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Agents API, Authentication API, General API, and 5 more. Tagged areas include Company, MCP, Observability, AI Agents, and Telemetry.


  The Shinzo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Shinzo''s developer surface includes authentication, documentation, API reference, getting-started guide, and 18 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Shinzo API Rules
  rule_count: 54
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 3
  slug: shinzo-ai-rules
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 15.1
      score: 13.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.72
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 71.5
    developer_ergonomics: 46.5
    discoverability: 71.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Shinzo Authentication
  slug: shinzo-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Shinzo Domain Security
  slug: shinzo-ai-domain-security
  summary_line: DMARC
slug: shinzo-ai
tags:
- Company
- MCP
- Observability
- AI Agents
- Telemetry
- OpenTelemetry
- Analytics
website: https://shinzo.ai
---
