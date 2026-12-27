---
access_model:
  confidence: high
  label: Enterprise sales-gated
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.fullcast.com/plans-and-pricing-2/
  - https://support.fullcast.com/docs/enable-ai-features.md
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Fullcast''s remote Model Context Protocol server, exposing go-to-market planning, territory and team hierarchy, coverage, targets, reporting, commissions and document operations to external AI clients '
  name: Fullcast MCP Server
  slug: fullcast-mcp-server
- description: The Copy.ai Workflows API, acquired by Fullcast in October 2025 and documented on Fullcast's own support host as Fullcast Copy.ai. Programmatically starts GTM workflow runs, polls run status, and regi
  name: Fullcast Copy.ai Workflows API
  slug: fullcast-copyai-workflows-api
- baseURL: https://assistant.fullcast.io
  baseurl_source: declared
  description: The Copilot Api API from Fullcast — 10 operation(s) for copilot api.
  name: Fullcast Copilot API
  phrasing_intents:
  - id: chat_copilot_api_v1_chat_post
    intent: Chat with the assistant
    question: How do I send a message to the assistant and get a reply?
  - id: get_messages_copilot_api_v1_chat_messages_get
    intent: Get chat messages
    question: What messages have been exchanged in a chat session?
  - id: submit_feedback_copilot_api_v1_chat_feedback_post
    intent: Submit feedback on a chat message
    question: How do I rate a specific assistant message?
  - id: stop_chat_copilot_api_v1_chat_stop_post
    intent: Stop an ongoing chat stream
    question: How do I cancel a chat that is still streaming?
  - id: create_session_copilot_api_v1_chat_session_post
    intent: Create or update a chat session
    question: How do I start a new chat session?
  - id: list_sessions_copilot_api_v1_chat_sessions_get
    intent: List active chat sessions
    question: Which chat sessions are currently active?
  - id: get_session_copilot_api_v1_chat_session__session_id__get
    intent: Get a chat session
    question: What are the details of a specific chat session?
  - id: delete_session_copilot_api_v1_chat_session__session_id__delete
    intent: Delete a chat session
    question: How do I delete a chat session?
  phrasing_ops: 15
  slug: fullcast-copilot-api-api
- baseURL: https://assistant.fullcast.io
  baseurl_source: declared
  description: The Mcp Info API from Fullcast — 1 operation(s) for mcp info.
  name: Fullcast Mcp Info API
  phrasing_intents:
  - id: mcp_info_mcp_info_get
    intent: Get MCP server information
    question: What version and build is the MCP server running?
  phrasing_ops: 1
  slug: fullcast-mcp-info-api
- baseURL: https://assistant.fullcast.io
  baseurl_source: declared
  description: The .well Known API from Fullcast — 2 operation(s) for .well known.
  name: Fullcast .well Known API
  phrasing_intents:
  - id: discovery__well_known_oauth_authorization_server_get
    intent: Get the OAuth authorization server metadata
    question: Where is the OAuth authorization server endpoint for Fullcast?
  - id: protected_resource_metadata__well_known_oauth_protected_resource_get
    intent: Get the OAuth protected resource metadata
    question: Which scopes and claims does the protected resource accept?
  phrasing_ops: 2
  slug: fullcast-well-known-api
- baseURL: https://app.fullcast.io/mcp
  baseurl_source: declared
  description: The oauth API from Fullcast — 5 operation(s) for oauth.
  name: Fullcast OAUTH API
  phrasing_intents:
  - id: register_client_oauth_register_post
    intent: Register an OAuth client dynamically
    question: How do I register a new OAuth client with redirect URIs?
  - id: authorize_oauth_authorize_get
    intent: Start the OAuth authorization flow
    question: How do I send a user to the authorization page?
  - id: oauth_callback_options_oauth_callback_options
    intent: Preflight the OAuth callback
    question: What CORS preflight does the OAuth callback accept?
  - id: oauth_callback_oauth_callback_get
    intent: Complete the OAuth flow and exchange the code
    question: How do I finish OAuth login with the code from the callback?
  - id: token_exchange_oauth_token_post
    intent: Exchange an authorization code for tokens
    question: How do I turn an OAuth authorization code into access and refresh tokens?
  - id: userinfo_oauth_userinfo_get
    intent: Get the signed-in user's profile
    question: How do I get the user's profile from the session token?
  phrasing_ops: 6
  slug: fullcast-oauth-api
artifact_total: 20
asyncapis:
- description: ''
  name: Fullcast Copy Ai Webhooks
  slug: fullcast-copy-ai-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.fullcast.com/feed/
- group: auth
  href: https://artifacts.apis.io/fullcast/authentication/fullcast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fullcast-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.fullcast.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.fullcast.com
- group: operate
  title: ''
  type: Support
  url: https://support.fullcast.com
- group: start
  title: ''
  type: GettingStarted
  url: https://support.fullcast.com/docs/log-in-to-fullcast-for-the-first-time.md
- group: company
  title: ''
  type: Blog
  url: https://www.fullcast.com/content-type/blog-post/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fullcast.com/plans-and-pricing-2/
- group: build
  title: ''
  type: Integrations
  url: https://www.fullcast.com/product/integrations/
- group: start
  title: ''
  type: Login
  url: https://app.fullcast.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fullcast.com/others/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.fullcast.com/security/
- group: auth
  href: https://artifacts.apis.io/fullcast/security/fullcast-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fullcast-trust-center.yml
- group: design
  href: https://artifacts.apis.io/fullcast/conformance/fullcast-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fullcast-conformance.yml
- group: auth
  href: https://artifacts.apis.io/fullcast/security/fullcast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fullcast-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fullcast/llms/fullcast-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fullcast-llms.txt
- group: agent
  href: https://artifacts.apis.io/fullcast/mcp/fullcast-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fullcast-mcp.yml
- group: build
  href: https://artifacts.apis.io/fullcast/mcp/fullcast-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fullcast-tool-crosswalk.yml
- group: docs
  href: https://artifacts.apis.io/fullcast/openapi/_original/fullcast-assistant-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/fullcast-assistant-openapi-original.json
- group: agent
  href: https://artifacts.apis.io/fullcast/well-known/fullcast-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fullcast-well-known.yml
- group: design
  href: https://artifacts.apis.io/fullcast/conventions/fullcast-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fullcast-conventions.yml
- group: design
  href: https://artifacts.apis.io/fullcast/errors/fullcast-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fullcast-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fullcast/data-model/fullcast-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fullcast-data-model.yml
- group: design
  href: https://artifacts.apis.io/fullcast/lifecycle/fullcast-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fullcast-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fullcast.io
- group: operate
  href: https://artifacts.apis.io/fullcast/changelog/fullcast-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fullcast-changelog.yml
- group: design
  href: https://artifacts.apis.io/fullcast/asyncapi/fullcast-copy-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fullcast-copy-ai-webhooks.yml
- group: build
  href: https://artifacts.apis.io/fullcast/packages/fullcast-packages.yml
  title: ''
  type: Packages
  url: packages/fullcast-packages.yml
- group: agent
  href: https://artifacts.apis.io/fullcast/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/fullcast/overlays/fullcast-assistant-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fullcast-assistant-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/fullcast/plans/fullcast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fullcast-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fullcast/rate-limits/fullcast-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fullcast-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/fullcast/sandbox/fullcast-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fullcast-sandbox.yml
- group: docs
  title: ''
  type: APIReference
  url: https://assistant.fullcast.io/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://support.fullcast.com/apidocs/quick-start-guide.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fullcast.com/others/terms-of-service/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/copy-ai
- group: auth
  href: https://artifacts.apis.io/fullcast/scopes/fullcast-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fullcast-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/fullcast/terms/fullcast-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fullcast-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fullcast/privacy/fullcast-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fullcast-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fullcast/compliance/fullcast-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fullcast-compliance.yml
- group: other
  href: https://artifacts.apis.io/fullcast/eligibility/fullcast-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fullcast-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fullcast/data-license/fullcast-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fullcast-data-license.yml
created: '2026-07-17'
description: Fullcast is a revenue orchestration platform for go-to-market teams that unifies sales planning and execution into one continuous engine. Its products — Fullcast Plan (territory, quota and headcount management with dynamic territory design and instant lead and account routing), Fullcast Revenue Intelligence (AI-validated forecasting that parses buying signals), and Fullcast Pay (real-time incentive and commission management) — share a single data model and are increasingly delivered through agentic orchestration that automates RevOps tasks. Fullcast integrates with Salesforce, Microsoft Dynamics, HubSpot, Workday, major data warehouses and billing systems through a RESTful integration layer, and is SOC 2 Type 2 and GDPR compliant. Backed by Cowboy Ventures.
finops:
- has_sources: true
  method: derived
  name: Fullcast Finops
  primary_unit: ''
  service_category: ''
  slug: fullcast-finops
  template: true
image: https://www.fullcast.com/wp-content/uploads/2026/07/Fullcast-plan-to-pay-1024x576.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.fullcast.io requiring OAuth.
  name: Fullcast MCP Server
  slug: fullcast-mcp-yml
modified: '2026-10-06'
name: Fullcast
nav: Providers
network: true
overview: 'Fullcast publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Copilot API, Mcp Info API, .well Known API, and 3 more. Tagged areas include Company, Enterprise, Revenue Operations, Sales Planning, and Territory Management.


  The Fullcast catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Fullcast''s developer surface includes authentication, documentation, support, getting-started guide, engineering blog, pricing, changelog, and 36 more developer resources.'
plans:
- name: Fullcast Plans Pricing
  plan_count: 3
  slug: fullcast-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Fullcast Rate Limits
  slug: fullcast-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Fullcast API Rules
  rule_count: 50
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 5
  slug: fullcast-rules
scopes:
- name: Fullcast Scopes
  scope_count: 7
  slug: fullcast-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.89
  coverage:
    artifact_dirs: 39
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 58.0
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 55.9
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fullcast/fullcast-2026-07-25T215257.png
security:
- kind: authentication
  name: Fullcast Authentication
  slug: fullcast-authentication
  summary_line: apiKey/oauth2 · 5 schemes
- kind: domain-security
  name: Fullcast Domain Security
  slug: fullcast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Fullcast Trust Center
  slug: fullcast-trust-center
  summary_line: SOC 2 Type 2, GDPR
skill_count: 4
skills:
- name: Connect an AI client to the Fullcast MCP server
  slug: fullcast-connect-an-mcp-client
  url: https://artifacts.apis.io/fullcast/skills/fullcast-connect-an-mcp-client.md
- name: Explore a Fullcast go-to-market plan read-only
  slug: fullcast-explore-a-gtm-plan
  url: https://artifacts.apis.io/fullcast/skills/fullcast-explore-a-gtm-plan.md
- name: Move an account, person or product safely in Fullcast
  slug: fullcast-move-a-record-safely
  url: https://artifacts.apis.io/fullcast/skills/fullcast-move-a-record-safely.md
- name: Run a Fullcast Copy.ai workflow and collect the result
  slug: fullcast-run-a-copy-ai-workflow
  url: https://artifacts.apis.io/fullcast/skills/fullcast-run-a-copy-ai-workflow.md
slug: fullcast
tags:
- Company
- Enterprise
- Revenue Operations
- Sales Planning
- Territory Management
- Go-To-Market
- Incentive Compensation
- Forecasting
- Lead Routing
- MCP
- AI Agents
- Sales Compensation
website: https://www.fullcast.com
---
