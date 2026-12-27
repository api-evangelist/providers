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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 188
  human_in_the_loop: 17
  name: Kagura AI Agentic Access
  operation_count: 358
  slug: kagura-ai-com-agentic-access
  summary_line: 358 operations · 188 acting · 17 human-in-the-loop
api_count: 1
apis:
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'GDPR Art.17 / APPI 第22条 right-to-erasure self-service flow (Issue #360). Session-only auth (no API keys).'
  name: Kagura AI Account Erasure API
  slug: kagura-ai-com-account-erasure-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Sign-in providers: attach, detach and list the external login providers (Google, GitHub) of the current account — several ways to sign in to ONE account. Not to be confused with identity-links.'
  name: Kagura AI Account Linking API
  slug: kagura-ai-com-account-linking-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Set up, change or remove the signed-in account''s password (Issue #1678). Session-only auth (no API keys).'
  name: Kagura AI Account Password API
  slug: kagura-ai-com-account-password-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Admin: user management and system stats'
  name: Kagura AI Admin API
  slug: kagura-ai-com-admin-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Admin: deprecated alias of GET /api/v1/memory-health, removed in a later release'
  name: Kagura AI Admin Memory Health API
  slug: kagura-ai-com-admin-memory-health-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Admin: trigger Neural Memory recalibration'
  name: Kagura AI Admin Neural API
  slug: kagura-ai-com-admin-neural-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Admin: plan tier and quota management'
  name: Kagura AI Admin Plans API
  slug: kagura-ai-com-admin-plans-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Admin: referral grant ledger and per-grant revocation'
  name: Kagura AI Admin Referrals API
  slug: kagura-ai-com-admin-referrals-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Admin: signup-gate configuration and allowlist management'
  name: Kagura AI Admin Signup Gate API
  slug: kagura-ai-com-admin-signup-gate-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Admin: manually run Sleep Maintenance and undo individual merges'
  name: Kagura AI Admin Sleep API
  slug: kagura-ai-com-admin-sleep-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Admin: worker app identity and signing-secret lifecycle'
  name: Kagura AI Admin Worker Apps API
  slug: kagura-ai-com-admin-worker-apps-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Agent Memory Substrate (epic #885): per-context key→value scratch state lane with optional TTL. Structurally excluded from recall(). REST companion to the set_state / get_state MCP tools.'
  name: Kagura AI Agent State API
  slug: kagura-ai-com-agent-state-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Agent Control Plane preview: workspace Agent Registry, subtractive context bindings, and composed session bootstrap'
  name: Kagura AI Agents API
  slug: kagura-ai-com-agents-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Memory Analysis runs. REST companion to the 5 MCP tools (analyze_context / get_analysis / list_analyses / get_active_analysis / get_cluster). Behind a 4-stage gate: workspace owner + Pro tier + per-da'
  name: Kagura AI Analyses API
  slug: kagura-ai-com-analyses-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: MCP API key management
  name: Kagura AI API Keys API
  slug: kagura-ai-com-api-keys-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'DEPRECATED (Issue #555): legacy file attachment routes return HTTP 410 Gone. Use the `files` tag (`/api/v1/files/*`) instead.'
  name: Kagura AI Attachments API
  slug: kagura-ai-com-attachments-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: OAuth2 login and session management
  name: Kagura AI Authentication API
  slug: kagura-ai-com-authentication-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Closed-beta invite links (Issue #1581): a signed-in user mints a one-time link that lets one new person through the signup gate. Session auth only except the public preview, and the whole surface 404s'
  name: Kagura AI Beta Invites API
  slug: kagura-ai-com-beta-invites-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Create a signed handoff from Memory Cloud to the external billing service
  name: Kagura AI Billing Handoff API
  slug: kagura-ai-com-billing-handoff-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Admin: BM25 IDF drift observability (Issue #343). Cron is disabled by default and scheduled for production enablement in v0.14.0 alongside Privacy Policy (#359) and right-to-erasure (#360).'
  name: Kagura AI Bm25 Drift API
  slug: kagura-ai-com-bm25-drift-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Environment configuration management (admin)
  name: Kagura AI Config API
  slug: kagura-ai-com-config-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: External connector installation and callback flows (currently Slack)
  name: Kagura AI Connectors API
  slug: kagura-ai-com-connectors-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Per-context search settings
  name: Kagura AI Context Search Config API
  slug: kagura-ai-com-context-search-config-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Context management
  name: Kagura AI Contexts API
  slug: kagura-ai-com-contexts-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: External API keys (OpenAI, Cohere, etc.)
  name: Kagura AI External Keys API
  slug: kagura-ai-com-external-keys-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Platform-managed file storage (Issue #485). Presigned upload to Cloudflare R2, per-workspace quota.'
  name: Kagura AI Files API
  slug: kagura-ai-com-files-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: GitHub OAuth2 login and callback flow
  name: Kagura AI Github Oauth2 API
  slug: kagura-ai-com-github-oauth2-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Google OAuth2 login and callback flow
  name: Kagura AI Google Oauth2 API
  slug: kagura-ai-com-google-oauth2-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Neural Memory graph operations
  name: Kagura AI Graph API
  slug: kagura-ai-com-graph-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Identity links (Issue #1784): count several accounts of one person — each with its own sign-in — as one owner of their private contexts. Roles and workspace membership stay per account. Browser sessio'
  name: Kagura AI Identity Links API
  slug: kagura-ai-com-identity-links-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Internal service-authenticated plan and downgrade-eligibility endpoints
  name: Kagura AI Internal Billing API
  slug: kagura-ai-com-internal-billing-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Team member invitations
  name: Kagura AI Invitations API
  slug: kagura-ai-com-invitations-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: MCP server tools listing and status
  name: Kagura AI MCP API
  slug: kagura-ai-com-mcp-api-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Refresh the current user's OAuth-backed session credentials
  name: Kagura AI Me OAUTH API
  slug: kagura-ai-com-me-oauth-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Terms-of-service re-acceptance (Issue #1665): the signed-in user accepts the current TERMS_VERSION. 404s unless the deployment sets it.'
  name: Kagura AI Me Terms API
  slug: kagura-ai-com-me-terms-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: API key and OAuth credential management
  name: Kagura AI Member Credentials API
  slug: kagura-ai-com-member-credentials-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: MCP memory operations (remember, recall, forget, explore, reference)
  name: Kagura AI Memory API
  slug: kagura-ai-com-memory-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Per-context memory health report for the contexts the caller created
  name: Kagura AI Memory Health API
  slug: kagura-ai-com-memory-health-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Admin: neural memory configuration'
  name: Kagura AI Neural Config API
  slug: kagura-ai-com-neural-config-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: OAuth2 client management
  name: Kagura AI Oauth2 Server API
  slug: kagura-ai-com-oauth2-server-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Internal read-only observability API (observation credential only)
  name: Kagura AI Observability API
  slug: kagura-ai-com-observability-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Scoped read-only credentials for the observability API
  name: Kagura AI Observation Credentials API
  slug: kagura-ai-com-observation-credentials-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Isolated OpenID Connect provider for pre-registered confidential web clients
  name: Kagura AI Oidc API
  slug: kagura-ai-com-oidc-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Public REST API for search
  name: Kagura AI Public Search API
  slug: kagura-ai-com-public-search-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Referral program (Issue #1470): the caller''s own referral code and standing, plus code redemption. Session auth only, and the whole surface 404s unless the deployment sets ENABLE_REFERRALS.'
  name: Kagura AI Referrals API
  slug: kagura-ai-com-referrals-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Resource indexer runtime state
  name: Kagura AI Resource Indexer API
  slug: kagura-ai-com-resource-indexer-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: External data ingestion API
  name: Kagura AI Resource Ingest API
  slug: kagura-ai-com-resource-ingest-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Scoped integration management
  name: Kagura AI Resource Management API
  slug: kagura-ai-com-resource-management-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Owner-provisioned management grants
  name: Kagura AI Resource Management Grants API
  slug: kagura-ai-com-resource-management-grants-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Resource schema registry
  name: Kagura AI Resource Schema API
  slug: kagura-ai-com-resource-schema-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Resource token management
  name: Kagura AI Resource Tokens API
  slug: kagura-ai-com-resource-tokens-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Resource listing and event-history inspection
  name: Kagura AI Resources API
  slug: kagura-ai-com-resources-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Agent Memory Substrate (epic #885): append-only retrieval-helpful signal per (context, memory). Read-adjacent (Viewer+); collected but not auto-acted-on until the golden eval gate (#344) is green. RES'
  name: Kagura AI Retrieval Feedback API
  slug: kagura-ai-com-retrieval-feedback-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Zero-knowledge secret store (age ciphertext; server never decrypts)
  name: Kagura AI Secrets API
  slug: kagura-ai-com-secrets-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Share-key lifecycle, public recall, and share-session inspection
  name: Kagura AI Share Keys API
  slug: kagura-ai-com-share-keys-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Admin: Sleep Maintenance execution reports and audit log'
  name: Kagura AI Sleep Reports API
  slug: kagura-ai-com-sleep-reports-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: 'Admin: system administrator management'
  name: Kagura AI System Admins API
  slug: kagura-ai-com-system-admins-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: System health and info
  name: Kagura AI System API
  slug: kagura-ai-com-system-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: User profile and settings
  name: Kagura AI Users API
  slug: kagura-ai-com-users-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: OAuth2 discovery endpoints
  name: Kagura AI Well Known API
  slug: kagura-ai-com-well-known-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Authenticated connector-worker runtime configuration and deployment discovery
  name: Kagura AI Workers API
  slug: kagura-ai-com-workers-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Workspace dashboard and stats
  name: Kagura AI Workspace API
  slug: kagura-ai-com-workspace-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: ai-worker chat-ingest connector provisioning
  name: Kagura AI Workspace Connectors API
  slug: kagura-ai-com-workspace-connectors-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Workspace plan management (self-service)
  name: Kagura AI Workspace Plan API
  slug: kagura-ai-com-workspace-plan-api
- baseURL: https://memory.kagura-ai.com
  baseurl_source: declared
  description: Workspace CRUD operations
  name: Kagura AI Workspaces API
  slug: kagura-ai-com-workspaces-api
artifact_total: 79
common:
- group: other
  href: https://artifacts.apis.io/kagura-ai-com/capabilities/kagura-ai-com-capability-edges.yml
  title: Kagura AI Business Capability Map
  type: CapabilityMap
  url: capabilities/kagura-ai-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kagura-ai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/kagura-ai-com/well-known/kagura-ai-com-kagura-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kagura-ai-com-kagura-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/kagura-ai-com/agentic-access/kagura-ai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kagura-ai-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kagura-ai-com/rules/kagura-ai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kagura-ai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kagura-ai-com/json-ld/kagura-ai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kagura-ai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/kagura-ai-com/vocabulary/kagura-ai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kagura-ai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kagura-ai-com/data-model/kagura-ai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kagura-ai-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/kagura-ai-com/conventions/kagura-ai-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kagura-ai-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/kagura-ai-com/conventions/kagura-ai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kagura-ai-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.kagura-ai.com/trust/
- group: auth
  href: https://artifacts.apis.io/kagura-ai-com/security/kagura-ai-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/kagura-ai-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/kagura-ai-com/errors/kagura-ai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kagura-ai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kagura-ai-com/conformance/kagura-ai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kagura-ai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kagura-ai-com/llms/kagura-ai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kagura-ai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/kagura-ai-com/mcp/kagura-ai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kagura-ai-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/kagura-ai-com/well-known/kagura-ai-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kagura-ai-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/kagura-ai-com/well-known/kagura-ai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kagura-ai-com-security.txt
- group: auth
  href: https://artifacts.apis.io/kagura-ai-com/well-known/kagura-ai-com-memory-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kagura-ai-com-memory-security.txt
- group: agent
  href: https://artifacts.apis.io/kagura-ai-com/well-known/kagura-ai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kagura-ai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kagura-ai-com/hosts/kagura-ai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kagura-ai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kagura-ai-com/vendors/kagura-ai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kagura-ai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kagura-ai.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.kagura-ai.com/help/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kagura-ai.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kagura-ai.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.kagura-ai.com/news/
- group: start
  title: ''
  type: Login
  url: https://memory.kagura-ai.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kagura-ai.com/help/guide/
- group: auth
  href: https://artifacts.apis.io/kagura-ai-com/security/kagura-ai-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kagura-ai-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kagura-ai-com/security/kagura-ai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kagura-ai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kagura-ai-com/security/kagura-ai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kagura-ai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kagura-ai.com/
created: '2026-11-13'
description: Kagura AI provides a shared memory platform that enables people and AI agents to store, recall, and manage decisions, context, and knowledge securely. The service offers cloud‑based memory storage, collaboration tools, and integrations with major AI models, aiming to preserve organizational memory and enhance AI‑human teamwork.
image: https://www.kagura-ai.com/og/en/home.png
json_schemas:
- name: ContextSearchConfigResponse
  property_count: 30
  slug: kagura-ai-com-context-search-config-response
- name: ContextSearchConfigUpdate
  property_count: 12
  slug: kagura-ai-com-context-search-config-update
- name: PatchMemoryRequest
  property_count: 13
  slug: kagura-ai-com-patch-memory-request
- name: PlanTierFeature
  property_count: 30
  slug: kagura-ai-com-plan-tier-feature
- name: RememberRequest
  property_count: 16
  slug: kagura-ai-com-remember-request
- name: WorkspaceConnectorCreateRequest
  property_count: 17
  slug: kagura-ai-com-workspace-connector-create-request
jsonld:
- class_count: 120
  name: Kagura Ai Com Context
  property_count: 347
  slug: kagura-ai-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at memory.kagura-ai.com.
  name: Kagura AI MCP Server
  slug: kagura-ai-com-mcp-yml
modified: '2026-11-13'
name: Kagura AI
nav: Providers
network: true
overview: 'Kagura AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 65 APIs, including Account Erasure API, Account Linking API, Account Password API, and 62 more. Tagged areas include Shared Memory, AI Agents, Cloud Platform, and Dashboards.


  The Kagura AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kagura AI''s developer surface includes support, getting-started guide, and 31 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Kagura AI API Rules
  rule_count: 49
  severity_counts:
    error: 27
    hint: 0
    info: 4
    warn: 18
  slug: kagura-ai-com-rules
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 41.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.51
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 62.8
    developer_ergonomics: 22.6
    discoverability: 78.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 65
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/kagura-ai-com/kagura-ai-com-2026-12-08T222315.png
security:
- kind: domain-security
  name: Kagura AI Domain Security
  slug: kagura-ai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kagura AI Vulnerability Disclosure
  slug: kagura-ai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Kagura AI Trust Center
  slug: kagura-ai-com-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 1
skills:
- name: authentication
  slug: kagura-ai-com-authentication
  url: https://artifacts.apis.io/kagura-ai-com/skills/kagura-ai-com-authentication.md
slug: kagura-ai-com
tags:
- Shared Memory
- AI Agents
- Cloud Platform
- Dashboards
website: https://kagura-ai.com/
---
