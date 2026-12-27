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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: ACI.dev Agentic Access
  operation_count: 15
  slug: aci-dev-agentic-access
  summary_line: 15 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.aci.dev
  baseurl_source: spec
  description: The app-configurations API from ACI.dev — 2 operation(s) for app-configurations.
  name: ACI.dev App Configurations API
  slug: aci-dev-app-configurations-api
- baseURL: https://api.aci.dev
  baseurl_source: spec
  description: The apps API from ACI.dev — 2 operation(s) for apps.
  name: ACI.dev Apps API
  slug: aci-dev-apps-api
- baseURL: https://api.aci.dev
  baseurl_source: spec
  description: The functions API from ACI.dev — 3 operation(s) for functions.
  name: ACI.dev Functions API
  slug: aci-dev-functions-api
- baseURL: https://api.aci.dev
  baseurl_source: spec
  description: The linked-accounts API from ACI.dev — 4 operation(s) for linked-accounts.
  name: ACI.dev Linked Accounts API
  slug: aci-dev-linked-accounts-api
artifact_total: 44
collections:
- collection_type: open
  name: ACI.dev app-configurations API
  slug: open-aci-dev-app-configurations-api
- collection_type: open
  name: ACI.dev app-configurations apps API
  slug: open-aci-dev-apps-api
- collection_type: open
  name: ACI.dev app-configurations functions API
  slug: open-aci-dev-functions-api
- collection_type: open
  name: ACI.dev app-configurations linked-accounts API
  slug: open-aci-dev-linked-accounts-api
- collection_type: open
  name: ACI.dev API
  slug: open-aci-dev
common:
- group: company
  title: ''
  type: Website
  url: https://www.aci.dev/
- group: agent
  href: https://artifacts.apis.io/aci-dev/agentic-access/aci-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aci-dev-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aci-dev/security/aci-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aci-dev-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aci-dev/authentication/aci-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aci-dev-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aci.dev
- group: docs
  title: ''
  type: Documentation
  url: https://aci.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://aci.dev/docs/introduction/quickstart.md
- group: docs
  title: API Reference Overview
  type: Documentation
  url: https://aci.dev/docs/api-reference/overview.md
- group: docs
  title: ACI.dev OpenAPI (authoritative)
  type: Documentation
  url: https://aci.dev/docs/api-reference/openapi.json
- group: docs
  title: SDK Introduction
  type: Documentation
  url: https://aci.dev/docs/sdk/intro.md
- group: docs
  title: Custom Functions
  type: Documentation
  url: https://aci.dev/docs/sdk/custom-functions.md
- group: docs
  title: MCP Servers Introduction
  type: Documentation
  url: https://aci.dev/docs/mcp-servers/introduction
- group: docs
  title: Agent Playground
  type: Documentation
  url: https://aci.dev/docs/agent-playground/introduction.md
- group: docs
  title: White-label OAuth2
  type: Documentation
  url: https://aci.dev/docs/advanced/oauth2-whitelabel.md
- group: docs
  title: llms.txt Documentation Index
  type: Documentation
  url: https://aci.dev/docs/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aipotheosis-labs
- group: build
  title: aci (open-source tool-calling platform)
  type: SourceCode
  url: https://github.com/aipotheosis-labs/aci
- group: build
  title: aci-mcp (Python MCP server)
  type: SourceCode
  url: https://github.com/aipotheosis-labs/aci-mcp
- group: build
  title: aci-mcp-node (Node/TypeScript MCP server)
  type: SourceCode
  url: https://github.com/aipotheosis-labs/aci-mcp-node
- group: build
  title: aci-python-sdk
  type: SDKs
  url: https://github.com/aipotheosis-labs/aci-python-sdk
- group: build
  title: aci-typescript-sdk
  type: SDKs
  url: https://github.com/aipotheosis-labs/aci-typescript-sdk
- group: build
  title: aci-agents (example agents)
  type: SourceCode
  url: https://github.com/aipotheosis-labs/aci-agents
- group: build
  title: aci-developer-docs
  type: SourceCode
  url: https://github.com/aipotheosis-labs/aci-developer-docs
- group: build
  title: gate22 (MCP gateway and control plane)
  type: SourceCode
  url: https://github.com/aipotheosis-labs/gate22
- group: build
  title: gate22-docs
  type: SourceCode
  url: https://github.com/aipotheosis-labs/gate22-docs
- group: docs
  title: ACI.dev Platform Console
  type: Documentation
  url: https://platform.aci.dev
- group: docs
  title: Aipolabs Discord
  type: Documentation
  url: https://discord.gg/nnqFSzq2ne
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aipotheosis-labs-aipolabs
- group: company
  title: '@AipoLabs on X'
  type: Twitter
  url: https://twitter.com/AipoLabs
- group: docs
  title: Aipotheosis Labs on YouTube
  type: Documentation
  url: https://www.youtube.com/@AipotheosisLabs
- group: commercial
  title: Apache License 2.0
  type: License
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: design
  href: https://artifacts.apis.io/aci-dev/vocabulary/aci-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aci-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aci-dev/rules/aci-dev-rules.yml
  title: ''
  type: SpectralRules
  url: rules/aci-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/aci-dev/json-ld/aci-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aci-dev-context.jsonld
created: '2026-05-25'
description: ACI.dev (Aipolabs Agent-Computer Interface) is an open-source tool-calling platform that hooks AI agents into 600+ pre-built tools through direct function calling or a unified Model Context Protocol server. Maintained by Aipotheosis Labs (Aipolabs) under Apache 2.0, ACI provides multi-tenant OAuth2 and API-key authentication, per-project App Configurations, natural-language permission guardrails, OpenAI- and Anthropic-compatible function definitions, Python and TypeScript SDKs, and the unified aci-mcp server with ACI_SEARCH_FUNCTIONS and ACI_EXECUTE_FUNCTION meta-tools. The sister project Gate22 adds an open-source MCP gateway and control plane for governing which tools agents can use, what they can do, and how it is audited.
examples:
- key_count: 2
  name: ACI.dev Execute Function Example
  slug: aci-dev-execute-function-example
- key_count: 2
  name: ACI.dev Link Oauth2 Account Example
  slug: aci-dev-link-oauth2-account-example
- key_count: 2
  name: ACI.dev Search Functions Example
  slug: aci-dev-search-functions-example
features:
- 600+ pre-built App integrations (Slack, Gmail, Zendesk, GitHub, Notion, Stripe, and more)
- Unified MCP server (aci-mcp) exposing ACI_SEARCH_FUNCTIONS and ACI_EXECUTE_FUNCTION meta-tools
- Apps MCP mode that surfaces a specific set of Apps as named MCP tools
- Node port (aci-mcp-node) for TypeScript-native MCP integration
- OpenAI-compatible and Anthropic-compatible function-definition output formats
- Multi-tenant end-user OAuth2 link flow, white-label OAuth2 for production branding
- Per-project App Configurations with function-level enable/disable and security-scheme overrides
- Natural-language permission filters that guardrail tool executions
- Custom functions SDK for registering proprietary tools alongside the catalog
- Agent Playground for prompting against the unified catalog before wiring it into production
- Python and TypeScript SDKs (aci-python-sdk, aci-typescript-sdk)
- Sister project gate22 — open-source MCP gateway and control plane for governance and audit across Cursor and other agentic IDEs
- Self-hostable backend, frontend portal, and SDKs under Apache 2.0
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aci-dev.png
integrations:
- Anthropic Claude (function definitions returned in Anthropic tool-use format)
- OpenAI (function definitions returned in OpenAI tool-use format)
- Model Context Protocol (Cursor, Claude Desktop, Claude Code, and other MCP clients)
- GitHub, Gmail, Slack, Zendesk, Notion, Stripe and 600+ other apps via the ACI catalog
json_schemas:
- name: AnthropicFunctionDefinition
  property_count: 3
  slug: aci-dev-anthropic-function-definition
- name: AppConfigurationPublic
  property_count: 10
  slug: aci-dev-app-configuration
- name: AppBasic
  property_count: 2
  slug: aci-dev-app
- name: AppBasicWithFunctions
  property_count: 3
  slug: aci-dev-app-with-functions
- name: FunctionExecute
  property_count: 2
  slug: aci-dev-function-execute
- name: FunctionExecutionResult
  property_count: 3
  slug: aci-dev-function-execution-result
- name: FunctionBasic
  property_count: 2
  slug: aci-dev-function
- name: LinkedAccountPublic
  property_count: 8
  slug: aci-dev-linked-account
- name: OpenAIFunctionDefinition
  property_count: 2
  slug: aci-dev-openai-function-definition
jsonld:
- class_count: 0
  name: Aci Dev Context
  property_count: 5
  slug: aci-dev-context
layout: provider
modified: '2026-05-25'
name: ACI.dev
nav: Providers
network: true
overview: 'ACI.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including App Configurations API, Apps API, Functions API, and 1 more. Tagged areas include Agent Infrastructure, Agents, Artificial Intelligence, Function Calling, and MCP.


  The ACI.dev catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  ACI.dev''s developer surface includes authentication, developer portal, documentation, getting-started guide, and 30 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ACI.dev — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: aci-dev-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: ACI.dev API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: aci-dev-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.2
  coverage:
    artifact_dirs: 15
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 27.3
    contract_quality: 72.9
    developer_ergonomics: 48.8
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aci-dev/aci-dev-2026-06-20T163831.png
security:
- kind: authentication
  name: ACI.dev Authentication
  slug: aci-dev-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ACI.dev Domain Security
  slug: aci-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aci-dev
tags:
- Agent Infrastructure
- Agents
- Artificial Intelligence
- Function Calling
- MCP
- OAuth
- Open Source
- Tool Calling
- Vibe Ops
- Authentication
website: https://www.aci.dev/
---
