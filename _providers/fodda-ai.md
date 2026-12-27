---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: Fodda (PSFK) Agentic Access
  operation_count: 167
  slug: fodda-ai-agentic-access
  summary_line: 167 operations · 32 acting
api_count: 5
apis:
- description: 'Hosted Model Context Protocol server at mcp.fodda.ai exposing 53 tools (tools-manifest.json, v1.46.79) over streamable-http (/mcp), SSE (/sse), a curated 17-tool Microsoft Copilot endpoint (/copilot) '
  name: Fodda MCP Server
  slug: fodda-mcp-server
- description: Agent-to-Agent endpoint at mcp.fodda.ai/a2a (JSONRPC, A2A protocolVersion 0.3.0) discovered from https://www.fodda.ai/.well-known/agent-card.json, declaring seven skills — brand intelligence, trend se
  name: Fodda Research Agent (A2A)
  slug: fodda-research-agent-a2a
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  description: The Accounts API from Fodda (PSFK) — 1 operation(s) for accounts.
  name: Fodda (PSFK) Accounts API
  phrasing_intents:
  - id: upgrade_account_status
    intent: Upgrade a trial account to full access
    question: How do I turn my trial account into a full account?
  phrasing_ops: 1
  slug: fodda-ai-accounts-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  description: The Admin API from Fodda (PSFK) — 1 operation(s) for admin.
  name: Fodda (PSFK) Admin API
  phrasing_intents:
  - id: force_registry_invalidation
    intent: Force the registry cache to refresh
    question: How do I clear the cached registry so it reloads fresh?
  phrasing_ops: 1
  slug: fodda-ai-admin-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  conformant_ops: 2
  description: The Analysts API from Fodda (PSFK) — 3 operation(s) for analysts.
  name: Fodda (PSFK) Analysts API
  phrasing_intents:
  - id: list_synthetic_expert_analysts
    intent: List expert analyst personas
    question: Which synthetic expert analyst personas are registered?
  - id: list_covered_analyst_brands
    intent: List analyst brands covered
    question: Which analyst brands do the specialists cover?
  - id: consult_analyst_turn
    intent: Ask an expert analyst a question
    question: How do I ask a synthetic expert analyst a question?
  phrasing_ops: 3
  slug: fodda-ai-analysts-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  description: The Brand Intelligence API from Fodda (PSFK) — 1 operation(s) for brand intelligence.
  name: Fodda (PSFK) Brand Intelligence API
  phrasing_intents:
  - id: get_brand_intelligence_profile
    intent: Get a brand signals dashboard
    question: What are the consolidated brand signals for a company?
  phrasing_ops: 1
  slug: fodda-ai-brand-intelligence-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  description: The Context API from Fodda (PSFK) — 1 operation(s) for context.
  name: Fodda (PSFK) Context API
  phrasing_intents:
  - id: url_context_extraction
    intent: Extract the main text from a web page
    question: How do I pull the main content out of a web page URL?
  phrasing_ops: 1
  slug: fodda-ai-context-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  description: The Copilot API from Fodda (PSFK) — 3 operation(s) for copilot.
  name: Fodda (PSFK) Copilot API
  phrasing_intents:
  - id: strategic_insight_retrieval__copilot_
    intent: Find high-level trends for Copilot
    question: What are the top macro trends for my Copilot session?
  - id: evidence_backed_grounding__copilot_
    intent: Get source articles for Copilot grounding
    question: Which source articles back a claim Copilot made?
  - id: quantitative_statistics__copilot_
    intent: Search metrics and expert quotes for Copilot
    question: Can Copilot search metrics and expert quotes by meaning?
  phrasing_ops: 3
  slug: fodda-ai-copilot-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Fodda (PSFK) — 1 operation(s) for health.
  name: Fodda (PSFK) Health API
  phrasing_intents:
  - id: v1_api_health_check
    intent: Check service availability
    question: Is the service up right now?
  phrasing_ops: 1
  slug: fodda-ai-health-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  description: The Log API from Fodda (PSFK) — 1 operation(s) for log.
  name: Fodda (PSFK) Log API
  phrasing_intents:
  - id: log_search_question
    intent: Log a search question
    question: How do I record a search question for later retrieval?
  phrasing_ops: 1
  slug: fodda-ai-log-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Offerings API from Fodda (PSFK) — 1 operation(s) for offerings.
  name: Fodda (PSFK) Offerings API
  phrasing_intents:
  - id: list_offerings_catalog
    intent: List the offerings catalog
    question: What offerings, tools and pricing plans are available?
  phrasing_ops: 1
  slug: fodda-ai-offerings-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  description: The Psfk API from Fodda (PSFK) — 1 operation(s) for psfk.
  name: Fodda (PSFK) Psfk API
  phrasing_intents:
  - id: postPsfkOverview
    intent: Get a macro trend summary
    question: What are the top macro trends in a given industry?
  phrasing_ops: 1
  slug: fodda-ai-psfk-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  conformant_ops: 2
  description: The Research API from Fodda (PSFK) — 9 operation(s) for research.
  name: Fodda (PSFK) Research API
  phrasing_intents:
  - id: get_pricing_map
    intent: Get the pricing map for research tools
    question: What does each research offering cost?
  - id: get_research_offerings_catalog
    intent: List all research tools
    question: Which research tools are available?
  - id: launch_autonomous_research_deep_dive
    intent: Launch an autonomous deep-dive research agent
    question: How do I trigger the research agent to explore a topic?
  - id: check_deep_research_status
    intent: Check a deep research job's status
    question: Has my deep research job finished?
  - id: research_chat_turn
    intent: Send a message to a research chat session
    question: How do I continue a research chat?
  - id: streaming_research_search
    intent: Stream research search results
    question: Can I stream search results as they come in?
  - id: create_scheduled_briefing
    intent: Create a scheduled briefing
    question: How do I get weekly briefings on a topic?
  - id: list_scheduled_briefings
    intent: List scheduled briefing schedules
    question: Which briefing schedules are configured?
  phrasing_ops: 11
  slug: fodda-ai-research-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  description: The Search API from Fodda (PSFK) — 5 operation(s) for search.
  name: Fodda (PSFK) Search API
  phrasing_intents:
  - id: domain_intelligence_parallel_search
    intent: Search all PSFK domain graphs
    question: Can I search every domain graph in PSFK at once?
  - id: expert_intelligence_parallel_search
    intent: Search specialist framework graphs
    question: Can I search the specialist and framework graphs together?
  - id: report_intelligence_parallel_search
    intent: Search industry research report graphs
    question: Can I search the industry research report graphs?
  - id: filtered_semantic_search
    intent: Search with metadata filters
    question: Can I filter a semantic search by metadata?
  - id: list_search_filters_keys
    intent: List available search filters
    question: Which filters can I use in a search?
  phrasing_ops: 5
  slug: fodda-ai-search-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  description: The Sources API from Fodda (PSFK) — 1 operation(s) for sources.
  name: Fodda (PSFK) Sources API
  phrasing_intents:
  - id: get_source_chunk_content
    intent: Get the text of a source chunk
    question: How do I read the actual text behind a source chunk?
  phrasing_ops: 1
  slug: fodda-ai-sources-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  description: The Spt API from Fodda (PSFK) — 1 operation(s) for spt.
  name: Fodda (PSFK) Spt API
  phrasing_intents:
  - id: validate_spt
    intent: Check a Stripe Shared Payment Token
    question: Is my Stripe Shared Payment Token still active?
  phrasing_ops: 1
  slug: fodda-ai-spt-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Supplemental API from Fodda (PSFK) — 110 operation(s) for supplemental.
  name: Fodda (PSFK) Supplemental API
  slug: fodda-ai-supplemental-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  description: The User API from Fodda (PSFK) — 5 operation(s) for user.
  name: Fodda (PSFK) User API
  phrasing_intents:
  - id: set_user_research_context_profile
    intent: Set a custom research context profile
    question: How do I set custom filters on my research context?
  - id: bulk_export_query_and_usage_history
    intent: Export query and usage history
    question: How much have I spent on queries this month?
  - id: bulk_export_consolidated_invoices_and_billing_summary
    intent: Export invoices and billing summary
    question: Can I get a consolidated CSV of my Stripe and Lava billing?
  - id: bulk_export_research_briefings_and_deliverables
    intent: Export research briefings and deliverables
    question: Can I download all my completed research briefings as a ZIP?
  - id: toggle_user_preference_setting
    intent: Toggle a user preference
    question: How do I turn a user preference on or off?
  phrasing_ops: 5
  slug: fodda-ai-user-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  description: The Human Agents API from Fodda (PSFK), for human agents.
  name: Fodda (PSFK) Human Agents API
  slug: fodda-ai-human-agents-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  description: The Catalog.okf API from Fodda (PSFK), for catalog.okf.
  name: Fodda (PSFK) Catalog.okf API
  slug: fodda-ai-catalog-okf-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  description: The Experts API from Fodda (PSFK), for experts.
  name: Fodda (PSFK) Experts API
  slug: fodda-ai-experts-api
- baseURL: https://api.fodda.ai
  baseurl_source: declared
  description: The Intelligence API from Fodda (PSFK), for intelligence.
  name: Fodda (PSFK) Intelligence API
  slug: fodda-ai-intelligence-api
- baseURL: https://api.fodda.ai/v1
  baseurl_source: declared
  description: The Graph Slice API from Fodda (PSFK), for graph slice.
  name: Fodda (PSFK) Graph Slice API
  phrasing_intents:
  - id: getGraphSlice
    intent: Preview a graph's trending topics
    question: Can I get a public preview of a knowledge graph's top trending topics?
  - id: graph_slice_json_ld
    intent: Get a Schema.org slice of a graph
    question: Can I get a Schema.org JSON-LD slice of a knowledge graph?
  phrasing_ops: 2
  slug: fodda-ai-graph-slice-api
- baseURL: https://api.fodda.ai/v1
  baseurl_source: declared
  description: The Graphs API from Fodda (PSFK), for graphs.
  name: Fodda (PSFK) Graphs API
  phrasing_intents:
  - id: getGraphs
    intent: List knowledge graphs
    question: Which knowledge graphs are available to search?
  - id: postGraphsByGraphIdSearch
    intent: Search a knowledge graph
    question: How do I find trends in a knowledge graph with a semantic query?
  - id: getGraphsByGraphIdNodesByNodeId
    intent: Get a knowledge graph node
    question: What properties does a single node in a knowledge graph have?
  - id: postGraphsByGraphIdNeighbors
    intent: Explore a knowledge graph from a node
    question: How do I explore the nodes connected to a starting node in a knowledge graph?
  - id: postGraphsByGraphIdEvidence
    intent: Get source evidence for a trend
    question: Where do the trends in a knowledge graph come from?
  - id: getGraphsByGraphIdLabelsByLabelValues
    intent: List values for a label
    question: What values can I filter a knowledge graph by?
  - id: getGraphsByGraphIdAdjacent
    intent: Find similar trends in a graph
    question: How do I find trends similar to one in a knowledge graph?
  - id: getGraphsByGraphIdStatistics
    intent: Search statistics in a graph
    question: Can I search curated statistics and data points in a knowledge graph?
  phrasing_ops: 18
  slug: fodda-ai-graphs-api
artifact_total: 53
asyncapis:
- description: ''
  name: Fodda Ai Event Surface
  slug: fodda-ai-event-surface
common:
- group: commercial
  href: https://artifacts.apis.io/fodda-ai/finops/fodda-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/fodda-ai-finops.yml
- group: design
  href: https://artifacts.apis.io/fodda-ai/rules/fodda-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/fodda-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/fodda-ai/json-ld/fodda-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fodda-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/fodda-ai/vocabulary/fodda-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fodda-ai-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/fodda-ai/lifecycle/fodda-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fodda-ai-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/fodda-ai/hosts/fodda-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fodda-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/fodda-ai/integrations/fodda-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fodda-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fodda-ai/vendors/fodda-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fodda-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/fodda-ai/packages/fodda-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/fodda-ai-packages.yml
- group: start
  title: ''
  type: Signup
  url: https://app.fodda.ai/connections
- group: other
  href: https://artifacts.apis.io/fodda-ai/capabilities/fodda-ai-capability-edges.yml
  title: Fodda (PSFK) Business Capability Map
  type: CapabilityMap
  url: capabilities/fodda-ai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://fodda.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.fodda.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fodda.ai/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.fodda.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.fodda.ai/connect
- group: operate
  title: ''
  type: Support
  url: https://www.fodda.ai/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.fodda.ai/faq
- group: company
  title: ''
  type: Blog
  url: https://www.fodda.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fodda-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fodda.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.fodda.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.fodda.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fodda.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fodda.ai/privacy
- group: agent
  href: https://artifacts.apis.io/fodda-ai/llms/fodda-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fodda-ai-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://www.fodda.ai/llms.txt
- group: agent
  href: https://artifacts.apis.io/fodda-ai/well-known/fodda-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fodda-ai-well-known.yml
- group: other
  title: Fodda APIs.json (provider-hosted, v0.18)
  type: APIsJSON
  url: https://www.fodda.ai/apis.json
- group: docs
  title: Fodda Public API OpenAPI 3.1 (provider-hosted)
  type: OpenAPI
  url: https://www.fodda.ai/openapi.public.json
- group: other
  title: Fodda API capabilities manifest (provider-hosted, REST and MCP)
  type: CapabilityManifest
  url: https://www.fodda.ai/api-capabilities.json
- group: other
  title: RFC 9727 api-catalog linkset (provider-hosted)
  type: APICatalog
  url: https://www.fodda.ai/.well-known/api-catalog.json
- group: other
  href: https://artifacts.apis.io/fodda-ai/a2a/fodda-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fodda-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/fodda-ai/mcp/fodda-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fodda-ai-mcp.yml
- group: build
  href: https://artifacts.apis.io/fodda-ai/mcp/fodda-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fodda-ai-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/fodda-ai/packages/fodda-ai-packages.yml
  title: ''
  type: Packages
  url: packages/fodda-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/fodda-ai/cli/fodda-ai-cli.yml
  title: ''
  type: CLI
  url: cli/fodda-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/fodda-ai/authentication/fodda-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fodda-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fodda-ai/scopes/fodda-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fodda-ai-scopes.yml
- group: other
  title: OIDC discovery (Clerk-delegated authorization server)
  type: OpenIDConnect
  url: https://clerk.fodda.ai/.well-known/openid-configuration
- group: design
  href: https://artifacts.apis.io/fodda-ai/conventions/fodda-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fodda-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/fodda-ai/errors/fodda-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fodda-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fodda-ai/data-model/fodda-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fodda-ai-data-model.yml
- group: other
  href: https://artifacts.apis.io/fodda-ai/overlays/fodda-ai-tags-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fodda-ai-tags-overlay.yaml
- group: build
  href: https://artifacts.apis.io/fodda-ai/examples/fodda-ai-examples.yml
  title: ''
  type: Examples
  url: examples/fodda-ai-examples.yml
- group: operate
  href: https://artifacts.apis.io/fodda-ai/rate-limits/fodda-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fodda-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fodda-ai/plans/fodda-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fodda-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fodda-ai/lifecycle/fodda-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fodda-ai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/fodda-ai/changelog/fodda-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fodda-ai-changelog.yml
- group: operate
  title: Fodda MCP server CHANGELOG (Keep a Changelog, semver)
  type: ChangeLog
  url: https://github.com/piers-fawkes/fodda-mcp/blob/main/CHANGELOG.md
- group: design
  href: https://artifacts.apis.io/fodda-ai/conformance/fodda-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fodda-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/fodda-ai/security/fodda-ai-trust-center.yml
  title: ''
  type: Compliance
  url: security/fodda-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fodda-ai/security/fodda-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fodda-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fodda-ai/security/fodda-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fodda-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fodda-ai/security/fodda-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fodda-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fodda-ai/security/fodda-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fodda-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fodda-ai/agentic-access/fodda-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fodda-ai-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/fodda-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fodda-ai/asyncapi/fodda-ai-event-surface.yml
  title: ''
  type: Webhooks
  url: asyncapi/fodda-ai-event-surface.yml
- group: other
  href: https://artifacts.apis.io/fodda-ai/regulatory/fodda-ai-regulatory-posture.yml
  title: ''
  type: AITransparency
  url: regulatory/fodda-ai-regulatory-posture.yml
- group: other
  href: https://artifacts.apis.io/fodda-ai/regulatory/fodda-ai-regulatory-posture.yml
  title: ''
  type: DataSubjectRequest
  url: regulatory/fodda-ai-regulatory-posture.yml
- group: other
  href: https://artifacts.apis.io/fodda-ai/regulatory/fodda-ai-regulatory-posture.yml
  title: ''
  type: ExitAssistance
  url: regulatory/fodda-ai-regulatory-posture.yml
- group: commercial
  href: https://artifacts.apis.io/fodda-ai/terms/fodda-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fodda-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fodda-ai/privacy/fodda-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fodda-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fodda-ai/eligibility/fodda-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fodda-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fodda-ai/ai-preferences/fodda-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fodda-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fodda-ai/data-license/fodda-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fodda-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fodda-ai/agent-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fodda.ai/.well-known/skills/index.json
created: '2026-09-19'
description: Fodda is the AI Context Layer, built with founding knowledge partner PSFK, exposing expert-curated knowledge graphs (retail, beauty, fashion, sports, food and beverage, travel, technology), callable Human Agent and Classic Agent digital twins, earnings-call intelligence across public companies, and live institutional data feeds (FRED, BLS, ECB, Eurostat, IMF PortWatch, SEC EDGAR, GLEIF, Federal Register, EUR-Lex, TED, EIA, Crossref, ROR and more). It is reachable from one data core via a REST API at api.fodda.ai (public OpenAPI 3.1 at https://www.fodda.ai/openapi.public.json), a remote Streamable HTTP MCP server at https://mcp.fodda.ai/mcp (OAuth or a personal connection URL), and an A2A agent discovered from /.well-known/agent-card.json. A free Base tier includes monthly API calls with no credit card required, then $0.50 per call, plus zero-onboarding HTTP 402 settlement via x402 (USDC on Base). Machine-readable manifests live at https://www.fodda.ai/apis.json, https://www.fodda.ai/api-capabilities.json
  and https://www.fodda.ai/llms.txt.
finops:
- has_sources: true
  method: derived
  name: Fodda (PSFK) Finops
  primary_unit: api call
  service_category: ''
  slug: fodda-ai-finops
  template: false
image: https://ucarecdn.com/6e7893d7-6b14-426b-83bc-574a3f72d6bc/foddafavicon.png
json_schemas:
- name: ApiResponse_2
  property_count: 8
  slug: fodda-ai-api-response-2
- name: ApiResponse
  property_count: 8
  slug: fodda-ai-api-response
- name: Graph
  property_count: 5
  slug: fodda-ai-graph
jsonld:
- class_count: 3
  name: Fodda Ai Context
  property_count: 13
  slug: fodda-ai-context
- class_count: 0
  name: Fodda Ai Retail Graph Slice Context
  property_count: 0
  slug: fodda-ai-retail-graph-slice
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fodda.ai.
  name: Fodda (PSFK) MCP Server
  slug: fodda-ai-mcp-yml
modified: '2026-09-19'
name: Fodda (PSFK)
nav: Providers
network: true
overview: 'Fodda (PSFK) publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Accounts API, Admin API, Analysts API, and 21 more. Tagged areas include Market Intelligence, Trend Research, Knowledge Graph, Consumer Insights, and Earnings Intelligence.


  The Fodda (PSFK) catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 1 Spectral governance ruleset.


  Fodda (PSFK)''s developer surface includes signup flow, documentation, API reference, getting-started guide, support, FAQ, engineering blog, and 62 more developer resources.'
plans:
- name: Fodda (PSFK) Plans Pricing
  plan_count: 4
  slug: fodda-ai-plans-pricing
- name: Fodda (PSFK) Price Estimates
  plan_count: 0
  slug: fodda-ai-price-estimates
random_paper: 37
rate_limits:
- limit_count: 2
  name: Fodda (PSFK) Rate Limits
  slug: fodda-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Fodda (PSFK) API Rules
  rule_count: 52
  severity_counts:
    error: 38
    hint: 0
    info: 4
    warn: 10
  slug: fodda-ai-rules
scopes:
- name: Fodda (PSFK) Scopes
  scope_count: 8
  slug: fodda-ai-scopes
  summary_line: 8 scopes · authorizationCode/deviceCode
score:
  band: exemplar
  composite: 74.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 19.5
      score: 46.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 74.33
  coverage:
    artifact_dirs: 50
    catalog_earned: 82.2
    catalog_earned_first_party: 20.0
    catalog_gap: 32.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 35.6
    contract_quality: 71.9
    developer_ergonomics: 69.8
    discoverability: 96.7
    operational_transparency: 61.9
  previous_composite: 74.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 81.8
      total: 22
    mcp: unknown
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 46.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fodda-ai/fodda-ai-2026-10-11T104547.png
security:
- kind: authentication
  name: Fodda (PSFK) Authentication
  slug: fodda-ai-authentication
  summary_line: apiKey/http/openIdConnect/oauth2 · 5 schemes
- kind: domain-security
  name: Fodda (PSFK) Domain Security
  slug: fodda-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fodda (PSFK) Vulnerability Disclosure
  slug: fodda-ai-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Fodda (PSFK) Trust Center
  slug: fodda-ai-trust-center
  summary_line: trust center published
skill_count: 11
skills:
- name: fodda-brand-intelligence
  slug: fodda-ai-brand-intelligence
  url: https://artifacts.apis.io/fodda-ai/skills/fodda-ai-brand-intelligence.md
- name: fodda-category-trend-watch
  slug: fodda-ai-category-trend-watch
  url: https://artifacts.apis.io/fodda-ai/skills/fodda-ai-category-trend-watch.md
- name: fodda-commission-expert-deliverable
  slug: fodda-ai-commission-expert-deliverable
  url: https://artifacts.apis.io/fodda-ai/skills/fodda-ai-commission-expert-deliverable.md
- name: fodda-competitive-landscape-brief
  slug: fodda-ai-competitive-landscape-brief
  url: https://artifacts.apis.io/fodda-ai/skills/fodda-ai-competitive-landscape-brief.md
- name: fodda-deep-research
  slug: fodda-ai-deep-research
  url: https://artifacts.apis.io/fodda-ai/skills/fodda-ai-deep-research.md
- name: fodda-earnings-divergence-read
  slug: fodda-ai-earnings-divergence-read
  url: https://artifacts.apis.io/fodda-ai/skills/fodda-ai-earnings-divergence-read.md
- name: fodda-fit-discovery
  slug: fodda-ai-fodda-fit-discovery
  url: https://artifacts.apis.io/fodda-ai/skills/fodda-ai-fodda-fit-discovery.md
- name: fodda-pitch-prep
  slug: fodda-ai-pitch-prep-pressure-test
  url: https://artifacts.apis.io/fodda-ai/skills/fodda-ai-pitch-prep-pressure-test.md
- name: search-graph
  slug: fodda-ai-search_graph
  url: https://artifacts.apis.io/fodda-ai/skills/fodda-ai-search_graph.md
- name: fodda-synthetic-consultant
  slug: fodda-ai-synthetic-consultant
  url: https://artifacts.apis.io/fodda-ai/skills/fodda-ai-synthetic-consultant.md
- name: fodda-ai-topic-brief
  slug: fodda-ai-topic-brief
  url: https://artifacts.apis.io/fodda-ai/skills/fodda-ai-topic-brief.md
slug: fodda-ai
tags:
- Market Intelligence
- Trend Research
- Knowledge Graph
- Consumer Insights
- Earnings Intelligence
- Brand Intelligence
- Research
- Institutional Data
- MCP
- A2A
- Agent-Native
- Machine Payments
- Company
website: https://fodda.ai/
---
