---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Barndoor Agentic Access
  operation_count: 26
  slug: barndoor-agentic-access
  summary_line: 26 operations · 12 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Python SDK for the Barndoor AI Platform. Wraps the Platform REST API, handles Auth0 PKCE login (`loginInteractive()`), discovers governed MCP tools, brokers OAuth connections to backend SaaS, and expo
  name: Barndoor Python SDK
  slug: python-sdk
- description: TypeScript SDK for the Barndoor AI Platform. Browser- and Node-friendly client for Auth0 PKCE login, governed MCP tool discovery, OAuth connection initiation, and proxying MCP / SSE requests through B
  name: Barndoor TypeScript SDK
  slug: typescript-sdk
- description: Go SDK for the Barndoor AI Platform. Server-side client for registering agents, managing MCP servers and policies, brokering OAuth connections, and proxying MCP requests from Go services.
  name: Barndoor Go SDK
  slug: go-sdk
- description: The official Rust SDK for the Model Context Protocol. Maintained under the Barndoor AI GitHub organization; provides primitives to build MCP clients and servers in Rust.
  name: Official MCP Rust SDK
  slug: official-mcp-rust-sdk
- description: Rust SDK for Cerbos, the policy-decision-point used by Barndoor for attribute-based access control. Lets Rust services request policy decisions from a Cerbos PDP.
  name: Cerbos Rust SDK
  slug: cerbos-sdk-rust
- description: Rust test suite that validates remote MCP servers against the MCP authorization specification - RFC 9728 (Protected Resource Metadata), RFC 8414 (Authorization Server Metadata), RFC 7591 (Dynamic Clie
  name: MCP OAuth Compliance Suite
  slug: mcp-auth-compliance
- description: Reference Python demo application showing how to plug Barndoor-governed MCP tools into a Crew AI multi-agent workflow.
  name: Barndoor + Crew AI Example
  slug: crew-ai-example
- baseURL: https://{organization_id}.platform.barndoor.ai
  baseurl_source: declared
  description: Manage AI agent registrations
  name: Barndoor Agents API
  phrasing_intents:
  - id: getAgentCounts
    intent: Count registered agents
    question: How many internal and external agents are registered?
  - id: unregisterAgent
    intent: Unregister an agent
    question: How do I unregister an agent without deleting its directory?
  - id: getAgent
    intent: Get an agent's details
    question: What application directory is an agent configured with?
  - id: listAgents
    intent: List registered agents
    question: Which agents are registered on the platform?
  - id: registerAgent
    intent: Register an agent
    question: How do I register a new agent with Barndoor?
  phrasing_ops: 5
  slug: barndoor-agents-api
- baseURL: https://{organization_id}.platform.barndoor.ai
  baseurl_source: declared
  description: Manage OAuth connections to MCP servers
  name: Barndoor Connections API
  phrasing_intents:
  - id: deleteConnection
    intent: Disconnect from a server
    question: How do I disconnect from a server and remove my credentials?
  - id: getConnectionStatus
    intent: Check a server connection
    question: Is my connection to a server still active?
  - id: initiateConnection
    intent: Start an OAuth connection to a server
    question: How do I start the OAuth flow to connect to a server?
  phrasing_ops: 3
  slug: barndoor-connections-api
- baseURL: https://{organization_id}.platform.barndoor.ai
  baseurl_source: declared
  description: Proxy requests to MCP servers
  name: Barndoor MCP Proxy API
  phrasing_intents:
  - id: proxyMcpRequest
    intent: Proxy an MCP JSON-RPC request
    question: How do I send a JSON-RPC request to a third-party MCP server?
  - id: proxySSERequest
    intent: Stream events from an MCP server
    question: How do I get real-time events from a third-party server?
  phrasing_ops: 2
  slug: barndoor-mcp-proxy-api
- baseURL: https://{organization_id}.platform.barndoor.ai
  baseurl_source: declared
  description: Manage access control policies for agents and servers
  name: Barndoor Policies API
  phrasing_intents:
  - id: clone_policy_admin_v2_policies__policy_id__clone_post
    intent: Clone a policy
    question: How do I make a copy of an existing policy?
  - id: disable_restriction_admin_policies_restrictions_disable__restriction_name__put
    intent: Disable a policy restriction
    question: How do I turn off a policy restriction for one agent?
  - id: enable_restriction_admin_policies_restrictions_enable__restriction_name__put
    intent: Enable a policy restriction
    question: How do I re-enable a policy restriction for one agent?
  - id: get_filter_definitions_admin_v2_policies_filter_definitions_get
    intent: List policy filter categories
    question: What filter categories are available for the policies list?
  - id: get_policies_summary_admin_v2_policies_summary_get
    intent: Summarize policies by status
    question: How many policies are in each status?
  - id: get_policy_admin_v2_policies__policy_id__get
    intent: Get a policy
    question: What rules and status does a specific policy have?
  - id: update_policy_admin_v2_policies__policy_id__patch
    intent: Update a policy
    question: How do I change the rules or status of an existing policy?
  - id: list_policies_admin_v2_policies_get
    intent: List policies
    question: Which policies apply to a particular MCP server?
  phrasing_ops: 10
  slug: barndoor-policies-api
- baseURL: https://{organization_id}.platform.barndoor.ai
  baseurl_source: declared
  description: The Policy API from Barndoor — 1 operation(s) for policy.
  name: Barndoor Policy API
  phrasing_intents:
  - id: publish_cerbos_policy_admin_policy_post
    intent: Publish a Cerbos policy
    question: How do I publish a new policy to Cerbos?
  phrasing_ops: 1
  slug: barndoor-policy-api
- baseURL: https://{organization_id}.platform.barndoor.ai
  baseurl_source: declared
  description: Manage MCP server instances
  name: Barndoor Servers API
  phrasing_intents:
  - id: createServer
    intent: Create an MCP server
    question: How do I create a new MCP server from a directory template?
  - id: listServers
    intent: List MCP servers
    question: Which MCP servers are available to my organization?
  - id: deleteServer
    intent: Delete an MCP server
    question: What happens to user connections when an MCP server is deleted?
  - id: getServer
    intent: Get an MCP server's details
    question: What is the connection status of a specific MCP server?
  - id: updateServer
    intent: Update an MCP server's configuration
    question: How do I change the OAuth credentials on an existing MCP server?
  phrasing_ops: 5
  slug: barndoor-servers-api
artifact_total: 165
asyncapis:
- description: ''
  name: Barndoor Webhooks
  slug: barndoor-webhooks
collections:
- collection_type: postman
  name: Barndoor Platform Agents API
  slug: postman-barndoor-agents-api
- collection_type: postman
  name: Barndoor Platform Agents Connections API
  slug: postman-barndoor-connections-api
- collection_type: postman
  name: Barndoor Platform Agents MCP Proxy API
  slug: postman-barndoor-mcp-proxy-api
- collection_type: postman
  name: Barndoor Platform Agents Policies API
  slug: postman-barndoor-policies-api
- collection_type: postman
  name: Barndoor Platform Agents Policy API
  slug: postman-barndoor-policy-api
- collection_type: postman
  name: Barndoor Platform Agents Servers API
  slug: postman-barndoor-servers-api
- collection_type: open
  name: Barndoor Platform Agents API
  slug: open-barndoor-agents-api
- collection_type: open
  name: Barndoor Platform Agents Connections API
  slug: open-barndoor-connections-api
- collection_type: open
  name: Barndoor Platform Agents MCP Proxy API
  slug: open-barndoor-mcp-proxy-api
- collection_type: open
  name: Barndoor Platform Agents Policies API
  slug: open-barndoor-policies-api
- collection_type: open
  name: Barndoor Platform Agents Policy API
  slug: open-barndoor-policy-api
- collection_type: open
  name: Barndoor Platform Agents Servers API
  slug: open-barndoor-servers-api
- collection_type: open
  name: Barndoor Platform API
  slug: open-barndoor
common:
- group: design
  href: https://artifacts.apis.io/barndoor/rules/barndoor-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/barndoor-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/barndoor/rules/barndoor-rules.yml
  title: ''
  type: Spectral
  url: rules/barndoor-rules.yml
- group: design
  href: https://artifacts.apis.io/barndoor/rules/barndoor-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/barndoor-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/barndoor/vocabulary/barndoor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/barndoor-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/barndoor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/barndoor/asyncapi/barndoor-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/barndoor-webhooks.yml
- group: design
  href: https://artifacts.apis.io/barndoor/data-model/barndoor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/barndoor-data-model.yml
- group: design
  href: https://artifacts.apis.io/barndoor/errors/barndoor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/barndoor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/barndoor/conformance/barndoor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/barndoor-conformance.yml
- group: other
  href: https://artifacts.apis.io/barndoor/overlays/barndoor-agents-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barndoor-agents-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/barndoor/llms/barndoor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/barndoor-llms.txt
- group: other
  href: https://artifacts.apis.io/barndoor/a2a/barndoor-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/barndoor-a2a.yml
- group: agent
  href: https://artifacts.apis.io/barndoor/mcp/barndoor-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/barndoor-mcp.yml
- group: auth
  href: https://artifacts.apis.io/barndoor/well-known/barndoor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/barndoor-security.txt
- group: agent
  href: https://artifacts.apis.io/barndoor/well-known/barndoor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/barndoor-well-known.yml
- group: other
  href: https://artifacts.apis.io/barndoor/hosts/barndoor-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/barndoor-hosts.yml
- group: build
  href: https://artifacts.apis.io/barndoor/integrations/barndoor-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/barndoor-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/barndoor/vendors/barndoor-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/barndoor-vendors.yml
- group: build
  href: https://artifacts.apis.io/barndoor/packages/barndoor-packages.yml
  title: ''
  type: Packages
  url: packages/barndoor-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://barndoor.ai/terms-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.barndoor.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://barndoor.ai/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://barndoor.ai/newsroom/
- group: start
  title: ''
  type: Login
  url: https://barndoor.ai/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.barndoor.ai/how-tos/llm-gateway-quickstart
- group: other
  href: https://artifacts.apis.io/barndoor/capabilities/barndoor-capability-edges.yml
  title: Barndoor Business Capability Map
  type: X-CapabilityMap
  url: capabilities/barndoor-capability-edges.yml
- group: operate
  title: ''
  type: Releases
  url: https://github.com/barndoor-ai/barndoor-python-sdk/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/barndoor-ai/barndoor-python-sdk/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/barndoor-ai/barndoor-python-sdk/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/barndoor-ai/barndoor-python-sdk/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/barndoor/overview
- group: agent
  href: https://artifacts.apis.io/barndoor/agentic-access/barndoor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/barndoor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/barndoor/security/barndoor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/barndoor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/barndoor/security/barndoor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/barndoor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/barndoor/authentication/barndoor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/barndoor-authentication.yml
- group: company
  title: ''
  type: Blog
  url: http://barndoor.ai/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/barndoor-ai
- group: company
  title: Barndoor AI
  type: Website
  url: https://barndoor.ai/
- group: docs
  title: Barndoor Developer Documentation
  type: Documentation
  url: https://docs.barndoor.ai/
- group: docs
  title: Barndoor API Reference
  type: APIReference
  url: https://docs.barndoor.ai/api-reference/introduction
- group: docs
  href: https://artifacts.apis.io/barndoor/openapi/_original/barndoor-openapi.yml
  title: Barndoor Platform API OpenAPI
  type: OpenAPI
  url: openapi/_original/barndoor-openapi.yml
- group: auth
  title: Authentication (Auth0 OAuth 2.0 with PKCE)
  type: Authentication
  url: https://docs.barndoor.ai/api-reference/introduction
- group: build
  title: Barndoor SDKs (Python, TypeScript, Go)
  type: SDKs
  url: https://docs.barndoor.ai/sdks/introduction
- group: start
  title: Barndoor App
  type: Portal
  url: https://app.barndoor.ai/
- group: start
  title: Barndoor Free Trial Signup
  type: Signup
  url: https://app.barndoor.ai/auth/signup/trial
- group: auth
  title: Platform API Tokens
  type: TokensManagement
  url: https://app.barndoor.ai/settings/tokens
- group: commercial
  title: Barndoor Pricing
  type: Pricing
  url: https://barndoor.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/barndoor/plans/barndoor-plans-pricing.yml
  title: Barndoor Plans (API Commons)
  type: Plans
  url: plans/barndoor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/barndoor/rate-limits/barndoor-rate-limits.yml
  title: Barndoor Rate Limits (API Commons)
  type: RateLimits
  url: rate-limits/barndoor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/barndoor/finops/barndoor-finops.yml
  title: Barndoor FinOps (FOCUS 1.3)
  type: FinOps
  url: finops/barndoor-finops.yml
- group: build
  title: Barndoor AI GitHub Org
  type: GitHub
  url: https://github.com/barndoor-ai
- group: auth
  title: Barndoor Security
  type: Security
  url: https://barndoor.ai/security/
- group: auth
  title: Barndoor Trust Center
  type: TrustCenter
  url: https://trust.barndoor.ai
- group: company
  title: About Barndoor AI
  type: About
  url: https://barndoor.ai/about-us/
- group: agent
  title: Barndoor MCP Catalog (60+ servers)
  type: MCPCatalog
  url: https://docs.barndoor.ai/mcp-servers/servers
- group: other
  title: Audit Log Export to S3-Compatible Storage
  type: LogExport
  url: https://docs.barndoor.ai/how-tos/log-export
- group: design
  href: https://artifacts.apis.io/barndoor/rules/barndoor-spectral-rules.yml
  title: Spectral Ruleset
  type: SpectralRules
  url: rules/barndoor-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/barndoor/vocabulary/barndoor-vocabulary.yaml
  title: Barndoor Vocabulary
  type: Vocabulary
  url: vocabulary/barndoor-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/barndoor/json-ld/barndoor-context.jsonld
  title: Barndoor JSON-LD Context
  type: JSONLD
  url: json-ld/barndoor-context.jsonld
- group: auth
  title: Compliance
  type: Compliance
  url: ''
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.barndoor.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/barndoor/terms/barndoor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/barndoor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/barndoor/compliance/barndoor-compliance.yml
  title: ''
  type: Attestations
  url: compliance/barndoor-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/barndoor/data-license/barndoor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/barndoor-data-license.yml
created: '2026-03-16'
description: Barndoor AI is the control plane for agentic AI, providing secure access and governance for AI agents and Model Context Protocol (MCP) servers. Founded in 2024 by Oren Michels (founder of Mashery), Barndoor enables enterprise IT, security, and developer teams to register agents, govern MCP server access through policy, broker OAuth connections to backend SaaS, and proxy MCP traffic with runtime policy enforcement and full audit trails. The Barndoor Platform REST API manages servers, connections, policies, agents, and MCP / SSE request proxying. Python, TypeScript, and Go SDKs are published on GitHub alongside Rust SDKs (Cerbos, official MCP, MCP OAuth compliance suite) and a Crew AI example. Deployment options include SaaS (trial), private cloud, and on-premises (Enterprise).
examples:
- key_count: 3
  name: Barndoor Agent Counts Example
  slug: barndoor-agent-counts-example
- key_count: 11
  name: Barndoor Agent Directory Base Example
  slug: barndoor-agent-directory-base-example
- key_count: 5
  name: Barndoor Agent Example
  slug: barndoor-agent-example
- key_count: 1
  name: Barndoor Agent Payload Example
  slug: barndoor-agent-payload-example
- key_count: 7
  name: Barndoor Agent Response Example
  slug: barndoor-agent-response-example
- key_count: 1
  name: Barndoor Clone Policy Example
  slug: barndoor-clone-policy-example
- key_count: 1
  name: Barndoor Connection Initiation Response Example
  slug: barndoor-connection-initiation-response-example
- key_count: 1
  name: Barndoor Connection Status Response Example
  slug: barndoor-connection-status-response-example
- key_count: 2
  name: Barndoor Create Server Example
  slug: barndoor-create-server-example
- key_count: 1
  name: Barndoor Delete Connection Example
  slug: barndoor-delete-connection-example
- key_count: 1
  name: Barndoor Delete Server Example
  slug: barndoor-delete-server-example
- key_count: 1
  name: Barndoor Disable Restriction Example
  slug: barndoor-disable-restriction-example
- key_count: 1
  name: Barndoor Enable Restriction Example
  slug: barndoor-enable-restriction-example
- key_count: 3
  name: Barndoor Error Example
  slug: barndoor-error-example
- key_count: 3
  name: Barndoor Filter Category Example
  slug: barndoor-filter-category-example
- key_count: 2
  name: Barndoor Filter Option Example
  slug: barndoor-filter-option-example
- key_count: 1
  name: Barndoor Get Agent Counts Example
  slug: barndoor-get-agent-counts-example
- key_count: 1
  name: Barndoor Get Agent Example
  slug: barndoor-get-agent-example
- key_count: 1
  name: Barndoor Get Connection Status Example
  slug: barndoor-get-connection-status-example
- key_count: 1
  name: Barndoor Get Filter Definitions Example
  slug: barndoor-get-filter-definitions-example
- key_count: 1
  name: Barndoor Get Policies Summary Example
  slug: barndoor-get-policies-summary-example
- key_count: 1
  name: Barndoor Get Policy Example
  slug: barndoor-get-policy-example
- key_count: 1
  name: Barndoor Get Server Example
  slug: barndoor-get-server-example
- key_count: 2
  name: Barndoor Initiate Connection Example
  slug: barndoor-initiate-connection-example
- key_count: 1
  name: Barndoor List Agents Example
  slug: barndoor-list-agents-example
- key_count: 1
  name: Barndoor List Policies Example
  slug: barndoor-list-policies-example
- key_count: 1
  name: Barndoor List Policy Revisions Example
  slug: barndoor-list-policy-revisions-example
- key_count: 1
  name: Barndoor List Servers Example
  slug: barndoor-list-servers-example
- key_count: 6
  name: Barndoor Pagination Meta Example
  slug: barndoor-pagination-meta-example
- key_count: 14
  name: Barndoor Policy Detail Example
  slug: barndoor-policy-detail-example
- key_count: 7
  name: Barndoor Policy Revision Summary Example
  slug: barndoor-policy-revision-summary-example
- key_count: 1
  name: Barndoor Policy Rule Condition Example
  slug: barndoor-policy-rule-condition-example
- key_count: 5
  name: Barndoor Policy Rule Example
  slug: barndoor-policy-rule-example
- key_count: 13
  name: Barndoor Policy Summary Example
  slug: barndoor-policy-summary-example
- key_count: 2
  name: Barndoor Proxy Mcp Request Example
  slug: barndoor-proxy-mcp-request-example
- key_count: 2
  name: Barndoor Proxy Sserequest Example
  slug: barndoor-proxy-sserequest-example
- key_count: 1
  name: Barndoor Publish Cerbos Policy Example
  slug: barndoor-publish-cerbos-policy-example
- key_count: 2
  name: Barndoor Register Agent Example
  slug: barndoor-register-agent-example
- key_count: 6
  name: Barndoor Server Create Request Example
  slug: barndoor-server-create-request-example
- key_count: 3
  name: Barndoor Server Create Response Example
  slug: barndoor-server-create-response-example
- key_count: 5
  name: Barndoor Server Summary Example
  slug: barndoor-server-summary-example
- key_count: 5
  name: Barndoor Server Update Request Example
  slug: barndoor-server-update-request-example
- key_count: 1
  name: Barndoor Unregister Agent Example
  slug: barndoor-unregister-agent-example
- key_count: 7
  name: Barndoor Update Policy Example
  slug: barndoor-update-policy-example
- key_count: 2
  name: Barndoor Update Server Example
  slug: barndoor-update-server-example
- key_count: 2
  name: Barndoor Validate Policy Example
  slug: barndoor-validate-policy-example
- key_count: 4
  name: Barndoor Validate Policy Request Example
  slug: barndoor-validate-policy-request-example
- key_count: 3
  name: Barndoor Validate Policy Response Example
  slug: barndoor-validate-policy-response-example
features:
- description: Secure access control and policy enforcement for Model Context Protocol servers.
  name: MCP Governance
- description: Continuous governance applied at the moment AI agents act, not just at login.
  name: Runtime Policy Enforcement
- description: Precise, scoped access for agents - not broad human-level permissions.
  name: Right-Sized Permissions
- description: Dynamically surface only policy-compliant MCP tools, optimizing the context window.
  name: Context Filtering
- description: Register internal and external agents, group them, and track activity.
  name: AI Agent Registry
- description: Initiate and manage OAuth 2.0 connections from agents to backend SaaS.
  name: OAuth Connection Brokering
- description: Streaming proxy that injects credentials and enforces policy on every MCP and SSE request.
  name: MCP / SSE Proxying
- description: Create, clone, version, validate, and apply Cerbos-based RBAC and ABAC policies.
  name: Policy Authoring (RBAC/ABAC)
- description: Complete audit trails for every AI action, applied policy, and outcome.
  name: Audit Dashboards and Activity Logs
- description: Stream audit events as gzipped JSON Lines to S3 / GCS / MinIO / SeaweedFS buckets.
  name: Audit Log Export
- description: Centralized visibility into unauthorized AI apps and agents in the environment.
  name: Shadow AI Discovery
- description: Connect to existing enterprise IdPs (Keycloak-based) for SSO and identity.
  name: Identity Provider Integration
- description: Five dedicated outbound IPs for whitelisting Barndoor traffic at MCP servers.
  name: Static Egress IPs
- description: SaaS, private cloud, and on-premises deployment options for sensitive environments.
  name: Private and On-Prem Deployment
finops:
- has_sources: true
  method: derived
  name: Barndoor Finops
  primary_unit: ''
  service_category: ''
  slug: barndoor-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/barndoor.png
json_schemas:
- name: AgentCounts
  property_count: 3
  slug: barndoor-agent-counts
- name: AgentDirectoryBase
  property_count: 11
  slug: barndoor-agent-directory-base
- name: AgentPayload
  property_count: 1
  slug: barndoor-agent-payload
- name: AgentResponse
  property_count: 7
  slug: barndoor-agent-response
- name: Agent
  property_count: 5
  slug: barndoor-agent
- name: ConnectionInitiationResponse
  property_count: 1
  slug: barndoor-connection-initiation-response
- name: ConnectionStatusResponse
  property_count: 1
  slug: barndoor-connection-status-response
- name: Error
  property_count: 3
  slug: barndoor-error
- name: FilterCategory
  property_count: 3
  slug: barndoor-filter-category
- name: FilterOption
  property_count: 2
  slug: barndoor-filter-option
- name: PaginationMeta
  property_count: 6
  slug: barndoor-pagination-meta
- name: PaginationResponse[AgentResponse]
  property_count: 2
  slug: barndoor-pagination-response-agent-response
- name: PaginationResponse[PolicyRevisionSummary]
  property_count: 2
  slug: barndoor-pagination-response-policy-revision-summary
- name: PaginationResponse[PolicySummary]
  property_count: 2
  slug: barndoor-pagination-response-policy-summary
- name: PaginationResponse_ServerResponse_
  property_count: 2
  slug: barndoor-pagination-response-server-response
- name: PolicyDetail
  property_count: 14
  slug: barndoor-policy-detail
- name: PolicyRevisionSummary
  property_count: 7
  slug: barndoor-policy-revision-summary
- name: PolicyRuleCondition
  property_count: 1
  slug: barndoor-policy-rule-condition
- name: PolicyRule
  property_count: 5
  slug: barndoor-policy-rule
- name: PolicySummaryResponse
  property_count: 5
  slug: barndoor-policy-summary-response
- name: PolicySummary
  property_count: 13
  slug: barndoor-policy-summary
- name: ServerCreateRequest
  property_count: 6
  slug: barndoor-server-create-request
- name: ServerCreateResponse
  property_count: 3
  slug: barndoor-server-create-response
- name: ServerDetail
  property_count: 6
  slug: barndoor-server-detail
- name: ServerSummary
  property_count: 5
  slug: barndoor-server-summary
- name: ServerUpdateRequest
  property_count: 5
  slug: barndoor-server-update-request
- name: UpdatePolicy
  property_count: 7
  slug: barndoor-update-policy
- name: ValidatePolicyRequest
  property_count: 4
  slug: barndoor-validate-policy-request
- name: ValidatePolicyResponse
  property_count: 3
  slug: barndoor-validate-policy-response
json_structures:
- name: Barndoor Agent Counts Structure
  property_count: 3
  slug: barndoor-agent-counts-structure
- name: Barndoor Agent Directory Base Structure
  property_count: 10
  slug: barndoor-agent-directory-base-structure
- name: Barndoor Agent Payload Structure
  property_count: 1
  slug: barndoor-agent-payload-structure
- name: Barndoor Agent Response Structure
  property_count: 7
  slug: barndoor-agent-response-structure
- name: Barndoor Agent Structure
  property_count: 5
  slug: barndoor-agent-structure
- name: Barndoor Connection Initiation Response Structure
  property_count: 1
  slug: barndoor-connection-initiation-response-structure
- name: Barndoor Connection Status Response Structure
  property_count: 1
  slug: barndoor-connection-status-response-structure
- name: Barndoor Error Structure
  property_count: 3
  slug: barndoor-error-structure
- name: Barndoor Filter Category Structure
  property_count: 3
  slug: barndoor-filter-category-structure
- name: Barndoor Filter Option Structure
  property_count: 2
  slug: barndoor-filter-option-structure
- name: Barndoor Pagination Meta Structure
  property_count: 6
  slug: barndoor-pagination-meta-structure
- name: Barndoor Policy Detail Structure
  property_count: 13
  slug: barndoor-policy-detail-structure
- name: Barndoor Policy Revision Summary Structure
  property_count: 7
  slug: barndoor-policy-revision-summary-structure
- name: Barndoor Policy Rule Condition Structure
  property_count: 1
  slug: barndoor-policy-rule-condition-structure
- name: Barndoor Policy Rule Structure
  property_count: 5
  slug: barndoor-policy-rule-structure
- name: Barndoor Policy Summary Structure
  property_count: 12
  slug: barndoor-policy-summary-structure
- name: Barndoor Server Create Request Structure
  property_count: 6
  slug: barndoor-server-create-request-structure
- name: Barndoor Server Create Response Structure
  property_count: 3
  slug: barndoor-server-create-response-structure
- name: Barndoor Server Detail Structure
  property_count: 0
  slug: barndoor-server-detail-structure
- name: Barndoor Server Summary Structure
  property_count: 5
  slug: barndoor-server-summary-structure
- name: Barndoor Server Update Request Structure
  property_count: 5
  slug: barndoor-server-update-request-structure
- name: Barndoor Update Policy Structure
  property_count: 6
  slug: barndoor-update-policy-structure
- name: Barndoor Validate Policy Request Structure
  property_count: 4
  slug: barndoor-validate-policy-request-structure
- name: Barndoor Validate Policy Response Structure
  property_count: 3
  slug: barndoor-validate-policy-response-structure
jsonld:
- class_count: 3
  name: Barndoor Context
  property_count: 14
  slug: barndoor-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.barndoor.ai over HTTP; 3 tools listed.
  name: Barndoor MCP Server
  slug: barndoor
modified: '2026-05-19'
name: Barndoor
nav: Providers
network: true
overview: 'Barndoor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Agents API, Connections API, MCP Proxy API, and 10 more. Tagged areas include AI Agents, AI Governance, MCP, Policy Enforcement, and OAuth.


  The Barndoor catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Barndoor''s developer surface includes getting-started guide, authentication, engineering blog, documentation, API reference, developer portal, signup flow, and 56 more developer resources.'
plans:
- name: Barndoor Plans Pricing
  plan_count: 3
  slug: barndoor-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 6
  name: Barndoor Rate Limits
  slug: barndoor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Barndoor — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: barndoor-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Barndoor API Rules
  rule_count: 62
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 8
  slug: barndoor-rules
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Barndoor API Rules
  rule_count: 21
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 10
  slug: barndoor-spectral-rules
score:
  band: exemplar
  composite: 72.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: base
      contribution: 2.14
      facet: open_source
      score: 89.3
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.41
  coverage:
    artifact_dirs: 46
    catalog_earned: 78.0
    catalog_earned_first_party: 12.0
    catalog_gap: 37.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.5
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 75.1
    developer_ergonomics: 61.0
    discoverability: 86.7
    operational_transparency: 57.1
  open_source:
    applies: true
    score: 89.3
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/barndoor/barndoor-2026-08-17T083336.png
security:
- kind: authentication
  name: Barndoor Authentication
  slug: barndoor-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Barndoor Domain Security
  slug: barndoor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Barndoor Vulnerability Disclosure
  slug: barndoor-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: barndoor-clone-and-update-policy
  slug: barndoor-clone-and-update-policy
  url: https://artifacts.apis.io/barndoor/skills/barndoor-clone-and-update-policy.md
- name: barndoor-connections-workflow
  slug: barndoor-connections-workflow
  url: https://artifacts.apis.io/barndoor/skills/barndoor-connections-workflow.md
slug: barndoor
solutions:
- description: Centralize AI governance, manage shadow AI, and enforce real-time access controls at scale.
  name: IT & Security Teams
- description: Deploy agents safely without custom security logic, with end-to-end policy across dev, staging, and prod.
  name: Developers
tags:
- AI Agents
- AI Governance
- MCP
- Policy Enforcement
- OAuth
- Identity
- Security
- Audit
- Control Plane
- Authentication
use_cases:
- description: Apply access policies and governance to AI agents across the organization.
  name: Enterprise AI Governance
- description: Centrally register, secure, and manage MCP server deployments for AI agents.
  name: MCP Server Management
- description: Coordinate multi-agent workflows with security and accountability controls.
  name: Agentic Workflow Orchestration
- description: Prevent unauthorized AI agent actions and limit data exfiltration.
  name: AI Security and Data Exfiltration Prevention
- description: Surface unauthorized AI apps and agents already running in the environment.
  name: Shadow AI Discovery
- description: Build agents safely with end-to-end policy enforcement via SDKs.
  name: Developer Tooling for Governed Agents
- description: Govern agents that work across Microsoft 365 (Excel, Outlook, Teams, OneDrive).
  name: Microsoft 365 Agent Governance
website: https://barndoor.ai/
---
