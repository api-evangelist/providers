---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 2
  name: Configure Agentic Access
  operation_count: 56
  slug: configure-dev-agentic-access
  summary_line: 56 operations · 35 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server exposing the configure_* profile tools (and tools of apps the user connected); documented at https://mcp.configure.dev (same server as https://connect.configure.dev) with OAuth disco
  name: Configure MCP Server
  slug: configure-mcp-server
- baseURL: https://api.configure.dev
  baseurl_source: declared
  description: The Auth API from Configure — 8 operation(s) for auth.
  name: Configure Auth API
  slug: configure-dev-auth-api
- baseURL: https://api.configure.dev
  baseurl_source: declared
  description: The Connectors API from Configure — 23 operation(s) for connectors.
  name: Configure Connectors API
  slug: configure-dev-connectors-api
- baseURL: https://api.configure.dev
  baseurl_source: declared
  description: The Files API from Configure — 4 operation(s) for files.
  name: Configure Files API
  slug: configure-dev-files-api
- baseURL: https://api.configure.dev
  baseurl_source: declared
  description: The Import API from Configure — 3 operation(s) for import.
  name: Configure Import API
  slug: configure-dev-import-api
- baseURL: https://api.configure.dev
  baseurl_source: declared
  description: The Profile API from Configure — 6 operation(s) for profile.
  name: Configure Profile API
  slug: configure-dev-profile-api
- baseURL: https://api.configure.dev
  baseurl_source: declared
  description: The Web API from Configure — 2 operation(s) for web.
  name: Configure Web API
  slug: configure-dev-web-api
- baseURL: https://api.configure.dev
  baseurl_source: declared
  description: The Webhooks API from Configure — 3 operation(s) for webhooks.
  name: Configure Webhooks API
  slug: configure-dev-webhooks-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/configure-dev/capabilities/configure-dev-capability-edges.yml
  title: Configure Business Capability Map
  type: CapabilityMap
  url: capabilities/configure-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/configure-dev/agentic-access/configure-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/configure-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/configure-dev/rate-limits/configure-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/configure-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/configure-dev/plans/configure-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/configure-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/configure-dev/rules/configure-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/configure-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/configure-dev/json-ld/configure-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/configure-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/configure-dev/vocabulary/configure-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/configure-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/configure-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/configure-dev/data-model/configure-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/configure-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/configure-dev/components/configure-dev-components.yml
  title: ''
  type: Components
  url: components/configure-dev-components.yml
- group: build
  href: https://artifacts.apis.io/configure-dev/cli/configure-dev-cli.yml
  title: ''
  type: CLI
  url: cli/configure-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/configure-dev/conventions/configure-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/configure-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/configure-dev/conventions/configure-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/configure-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/configure-dev/sandbox/configure-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/configure-dev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/configure-dev/scopes/configure-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/configure-dev-scopes.yml
- group: design
  href: https://artifacts.apis.io/configure-dev/lifecycle/configure-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/configure-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/configure-dev/errors/configure-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/configure-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/configure-dev/errors/configure-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/configure-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/configure-dev/conformance/configure-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/configure-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/configure-dev/overlays/configure-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/configure-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/configure-dev/llms/configure-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/configure-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/configure-dev/mcp/configure-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/configure-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/configure-dev/mcp/configure-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/configure-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/configure-dev/well-known/configure-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/configure-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/configure-dev/hosts/configure-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/configure-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/configure-dev/integrations/configure-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/configure-dev-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/configure-dev/packages/configure-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/configure-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/configure-dev/packages/configure-dev-packages.yml
  title: ''
  type: Packages
  url: packages/configure-dev-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.configure.dev`
- group: auth
  href: https://artifacts.apis.io/configure-dev/authentication/configure-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/configure-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/configure-dev/security/configure-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/configure-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://configure.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.configure.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.configure.dev/reference/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.configure.dev/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://configure.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://configure.dev/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://configure.dev/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://configure.dev/privacy.html
- group: agent
  title: ''
  type: LLMsTxt
  url: https://configure.dev/llms.txt
- group: commercial
  href: https://artifacts.apis.io/configure-dev/terms/configure-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/configure-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/configure-dev/privacy/configure-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/configure-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/configure-dev/eligibility/configure-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/configure-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/configure-dev/ai-preferences/configure-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/configure-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/configure-dev/data-license/configure-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/configure-dev-data-license.yml
created: '2026-11-04'
description: 'Configure (Configure AI, Inc., San Francisco, California; configure.dev) builds infrastructure for connecting AI agents, apps and chats. It is a user-owned system of record for agents: it recognizes the same user across agents and lets AI products securely read and write user-approved context -- memories imported from other agents, connected app data and preferences -- over a REST API and tool calls, with an embeddable approval flow, an MCP server, an SDK and a developer dashboard for managing agents and API keys.'
image: https://configure.dev/public/configure-link-preview-v2.png
json_schemas:
- name: CommitRequest
  property_count: 6
  slug: configure-dev-commit-request
- name: FetchUrlRequest
  property_count: 2
  slug: configure-dev-fetch-url-request
- name: FileNode
  property_count: 4
  slug: configure-dev-file-node
- name: FileWriteRequest
  property_count: 4
  slug: configure-dev-file-write-request
- name: FileWriteResult
  property_count: 2
  slug: configure-dev-file-write-result
- name: ImportJob
  property_count: 16
  slug: configure-dev-import-job
- name: MessageLineRegistrationRequest
  property_count: 4
  slug: configure-dev-message-line-registration-request
- name: ProfileSearchHit
  property_count: 14
  slug: configure-dev-profile-search-hit
- name: SearchRequest
  property_count: 2
  slug: configure-dev-search-request
- name: SendEmailResponse
  property_count: 4
  slug: configure-dev-send-email-response
- name: SignInMessageUrlRequest
  property_count: 16
  slug: configure-dev-sign-in-message-url-request
jsonld:
- class_count: 55
  name: Configure Dev Context
  property_count: 134
  slug: configure-dev-context
layout: provider
mcp_servers:
- description: Configure's official MCP server exposing the configure_* profile and connected-app tools. mcp.configure.dev and connect.configure.dev are documented as the same server; api.configure.dev/mcp serves de
  name: Configure MCP Server
  slug: configure-mcp-server
modified: '2026-11-04'
name: Configure
nav: Providers
network: true
overview: 'Configure publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth API, Connectors API, Files API, and 5 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Memory, and Personalization.


  The Configure catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Configure''s developer surface includes CLI, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 38 more developer resources.'
plans:
- name: Configure Plans Pricing
  plan_count: 4
  slug: configure-dev-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Configure Rate Limits
  slug: configure-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Configure API Rules
  rule_count: 49
  severity_counts:
    error: 37
    hint: 0
    info: 5
    warn: 7
  slug: configure-dev-rules
scopes:
- name: Configure Scopes
  scope_count: 7
  slug: configure-dev-scopes
  summary_line: 7 scopes
score:
  band: strong
  composite: 64.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.43
  coverage:
    artifact_dirs: 38
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 70.6
    developer_ergonomics: 74.4
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Configure Authentication
  slug: configure-dev-authentication
  summary_line: apiKey/http/oauth2/openIdConnect · 6 schemes
- kind: domain-security
  name: Configure Domain Security
  slug: configure-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: configure-on-maritime
  slug: configure-dev-configure-on-maritime
  url: https://artifacts.apis.io/configure-dev/skills/configure-dev-configure-on-maritime.md
- name: configure
  slug: configure-dev-configure
  url: https://artifacts.apis.io/configure-dev/skills/configure-dev-configure.md
slug: configure-dev
tags:
- Company
- Artificial Intelligence
- AI Agents
- Memory
- Personalization
- User Context
- MCP
website: https://configure.dev/
---
