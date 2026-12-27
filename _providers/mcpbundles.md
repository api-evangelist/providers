---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 2
  name: MCPBundles Agentic Access
  operation_count: 10
  slug: mcpbundles-agentic-access
  summary_line: 10 operations · 6 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The Local Runtime API from MCPBundles — 4 operation(s) for local runtime.
  name: MCPBundles Local Runtime API
  phrasing_intents:
  - id: local_runtime_heartbeat_api_local_runtime_heartbeat_post
    intent: Send a heartbeat from a local runtime
    question: How do I tell the MCPBundles server my local runtime is still running?
  - id: local_runtime_install_options_api_local_runtime_install_options__server_name__get
    intent: Get install options for a local MCP server
    question: What install options does a published MCP directory listing offer?
  - id: local_runtime_install_recipes_api_local_runtime_install_recipes__server_name__get
    intent: Get install recipes for a local MCP server
    question: Can I still fetch install recipes for a local MCP server with the legacy endpoint?
  - id: local_runtime_execute_api_local_runtime_connections__connection_key__tools__tool_name__execute_post
    intent: Execute a tool on a connected local runtime
    question: How do I run a tool on a local MCP runtime I'm connected to?
  phrasing_ops: 4
  slug: mcpbundles-local-runtime-api
- description: The Tunnel API from MCPBundles — 3 operation(s) for tunnel.
  name: MCPBundles Tunnel API
  phrasing_intents:
  - id: tunnel_expose_register_api_tunnel_expose_post
    intent: Expose a local port to the web
    question: How do I make my localhost server reachable from the internet?
  - id: tunnel_expose_revoke_api_tunnel_expose_delete
    intent: Revoke an exposed port
    question: How do I stop a port I exposed from being accessible?
  - id: tunnel_sessions_list_api_tunnel_sessions_get
    intent: List my connected devices
    question: Which devices are connected to my account right now?
  - id: tunnel_sessions_revoke_api_tunnel_sessions__connection_id__delete
    intent: Revoke one connected device
    question: How do I kick a forgotten device off my account?
  phrasing_ops: 4
  slug: mcpbundles-tunnel-api
- description: The Graph QL API from MCPBundles — 1 operation(s) for graph ql.
  name: MCPBundles Graph QL API
  phrasing_intents:
  - id: handle_http_get_graphql_get
    intent: Read the GraphQL introspection schema
    question: What does the GraphQL schema introspection return for my workspace?
  - id: handle_http_post_graphql_post
    intent: Run a GraphQL query or mutation
    question: How do I run a GraphQL query against my workspace?
  phrasing_ops: 2
  slug: mcpbundles-graph-ql-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/mcpbundles/overlays/mcpbundles-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mcpbundles-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mcpbundles/agentic-access/mcpbundles-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mcpbundles-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mcpbundles/plans/mcpbundles-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcpbundles-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mcpbundles/rules/mcpbundles-rules.yml
  title: ''
  type: Spectral
  url: rules/mcpbundles-rules.yml
- group: design
  href: https://artifacts.apis.io/mcpbundles/json-ld/mcpbundles-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mcpbundles-context.jsonld
- group: design
  href: https://artifacts.apis.io/mcpbundles/vocabulary/mcpbundles-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcpbundles-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mcpbundles/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mcpbundles/data-model/mcpbundles-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mcpbundles-data-model.yml
- group: build
  href: https://artifacts.apis.io/mcpbundles/cli/mcpbundles-cli.yml
  title: ''
  type: CLI
  url: cli/mcpbundles-cli.yml
- group: auth
  href: https://artifacts.apis.io/mcpbundles/authentication/mcpbundles-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mcpbundles-authentication.yml
- group: design
  href: https://artifacts.apis.io/mcpbundles/errors/mcpbundles-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mcpbundles-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mcpbundles/conformance/mcpbundles-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcpbundles-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcpbundles/llms/mcpbundles-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcpbundles-llms.txt
- group: agent
  href: https://artifacts.apis.io/mcpbundles/mcp/mcpbundles-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mcpbundles-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mcpbundles/well-known/mcpbundles-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcpbundles-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcpbundles/hosts/mcpbundles-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpbundles-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcpbundles/vendors/mcpbundles-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcpbundles-vendors.yml
- group: build
  href: https://artifacts.apis.io/mcpbundles/packages/mcpbundles-packages.yml
  title: ''
  type: SDKs
  url: packages/mcpbundles-packages.yml
- group: build
  href: https://artifacts.apis.io/mcpbundles/packages/mcpbundles-packages.yml
  title: ''
  type: Packages
  url: packages/mcpbundles-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.mcpbundles.com/security
- group: auth
  href: https://artifacts.apis.io/mcpbundles/security/mcpbundles-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mcpbundles-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mcpbundles/security/mcpbundles-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpbundles-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcpbundles.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mcpbundles.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.mcpbundles.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mcpbundles.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mcpbundles.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mcpbundles.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.mcpbundles.com/help
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.mcpbundles.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.mcpbundles.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mcpbundles.com/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://www.mcpbundles.com/register
- group: start
  title: ''
  type: Login
  url: https://www.mcpbundles.com/login
- group: commercial
  href: https://artifacts.apis.io/mcpbundles/terms/mcpbundles-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mcpbundles-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mcpbundles/privacy/mcpbundles-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mcpbundles-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mcpbundles/eligibility/mcpbundles-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mcpbundles-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mcpbundles/ai-preferences/mcpbundles-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mcpbundles-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mcpbundles/data-license/mcpbundles-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mcpbundles-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://mcpbundles.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.mcpbundles.com/.well-known/agent-skills/index.json
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://mcpbundles.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-18'
description: MCPBundles provides a searchable directory of Managed Cloud Platforms (MCP) and related tools. It offers a web interface and CLI to discover, connect, and manage MCP servers across various categories such as developer tools, marketing, analytics, collaboration, cloud, and social services. Users can publish their own MCP listings, explore integrations, and access documentation, pricing, and support resources. The platform aims to simplify MCP ecosystem navigation for developers and enterprises, enabling seamless tool integration and server management.
finops:
- has_sources: true
  method: derived
  name: MCPBundles Finops
  primary_unit: subscription
  service_category: ''
  slug: mcpbundles-finops
  template: false
image: https://www.mcpbundles.com/og-image.png
jsonld:
- class_count: 2
  name: Mcpbundles Context
  property_count: 4
  slug: mcpbundles-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mcpbundles.com.
  name: MCPBundles MCP Server
  slug: mcpbundles-mcp-yml
modified: '2026-10-18'
name: MCPBundles
nav: Providers
network: true
overview: 'MCPBundles publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Local Runtime API, Tunnel API, and Graph QL API. Tagged areas include Company, Directory, Managed Cloud Platforms, Tools, and Integration.


  The MCPBundles catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MCPBundles'' developer surface includes CLI, authentication, documentation, engineering blog, pricing, support, API reference, and 34 more developer resources.'
plans:
- name: MCPBundles Plans Pricing
  plan_count: 2
  slug: mcpbundles-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: MCPBundles API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: mcpbundles-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.48
  coverage:
    artifact_dirs: 36
    catalog_earned: 48.8
    catalog_earned_first_party: 8.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 46.8
    developer_ergonomics: 78.4
    discoverability: 58.3
    operational_transparency: 9.5
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mcpbundles/mcpbundles-2026-11-03T135407.png
security:
- kind: authentication
  name: MCPBundles Authentication
  slug: mcpbundles-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MCPBundles Domain Security
  slug: mcpbundles-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: MCPBundles Vulnerability Disclosure
  slug: mcpbundles-vulnerability-disclosure
  summary_line: no policy recorded
slug: mcpbundles
tags:
- Company
- Directory
- Managed Cloud Platforms
- Tools
- Integration
website: https://mcpbundles.com/
---
