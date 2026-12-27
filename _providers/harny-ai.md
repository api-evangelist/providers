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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 99
  human_in_the_loop: 7
  name: Harny Agentic Access
  operation_count: 187
  slug: harny-ai-agentic-access
  summary_line: 187 operations · 99 acting · 7 human-in-the-loop
api_count: 3
apis:
- description: Remote MCP server over Streamable HTTP. With no Authorization header it lists only provision_app; with a bearer app key or user key it lists the tools that key may call for memory, connected accounts,
  name: Harny MCP Server
  slug: harny-mcp-server
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The actions API from Harny, for actions.
  name: Harny Actions API
  slug: harny-ai-actions-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The apps API from Harny, for apps.
  name: Harny Apps API
  slug: harny-ai-apps-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The billing API from Harny, for billing.
  name: Harny Billing API
  slug: harny-ai-billing-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The bootstrap API from Harny, for bootstrap.
  name: Harny Bootstrap API
  slug: harny-ai-bootstrap-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The conflicts API from Harny, for conflicts.
  name: Harny Conflicts API
  slug: harny-ai-conflicts-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The console API from Harny, for console.
  name: Harny Console API
  slug: harny-ai-console-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The context API from Harny, for context.
  name: Harny Context API
  slug: harny-ai-context-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The context-sources API from Harny, for context-sources.
  name: Harny Context Sources API
  slug: harny-ai-context-sources-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The context-sources-push API from Harny, for context-sources-push.
  name: Harny Context Sources Push API
  slug: harny-ai-context-sources-push-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The handoffs API from Harny, for handoffs.
  name: Harny Handoffs API
  slug: harny-ai-handoffs-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The harness API from Harny, for harness.
  name: Harny Harness API
  slug: harny-ai-harness-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The health API from Harny, for health.
  name: Harny Health API
  slug: harny-ai-health-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The internal-infrastructure API from Harny, for internal-infrastructure.
  name: Harny Internal Infrastructure API
  slug: harny-ai-internal-infrastructure-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The memory-api API from Harny, for memory-api.
  name: Harny Memory API
  slug: harny-ai-memory-api-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The platform_chat API from Harny, for platform_chat.
  name: Harny Platform Chat API
  slug: harny-ai-platform-chat-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The platform-status API from Harny, for platform-status.
  name: Harny Platform Status API
  slug: harny-ai-platform-status-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The privacy API from Harny, for privacy.
  name: Harny Privacy API
  slug: harny-ai-privacy-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The public API from Harny, for public.
  name: Harny Public API
  slug: harny-ai-public-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The runtime-tokens API from Harny, for runtime-tokens.
  name: Harny Runtime Tokens API
  slug: harny-ai-runtime-tokens-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The tools API from Harny, for tools.
  name: Harny Tools API
  slug: harny-ai-tools-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The users API from Harny, for users.
  name: Harny Users API
  slug: harny-ai-users-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The vault API from Harny, for vault.
  name: Harny Vault API
  slug: harny-ai-vault-api
- baseURL: https://api.harny.ai
  baseurl_source: declared
  description: The vault-links API from Harny, for vault-links.
  name: Harny Vault Links API
  slug: harny-ai-vault-links-api
artifact_total: 41
common:
- group: agent
  href: https://artifacts.apis.io/harny-ai/agentic-access/harny-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/harny-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/harny-ai/rate-limits/harny-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/harny-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/harny-ai/plans/harny-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/harny-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/harny-ai/rules/harny-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/harny-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/harny-ai/json-ld/harny-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/harny-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/harny-ai/vocabulary/harny-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/harny-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/harny-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/harny-ai/data-model/harny-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/harny-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/harny-ai/cli/harny-ai-cli.yml
  title: ''
  type: CLI
  url: cli/harny-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/harny-ai/changelog/harny-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/harny-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/harny-ai/conventions/harny-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/harny-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/harny-ai/conventions/harny-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/harny-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/harny-ai/security/harny-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/harny-ai-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://harny.ai/changelog
- group: design
  href: https://artifacts.apis.io/harny-ai/lifecycle/harny-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/harny-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/harny-ai/errors/harny-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/harny-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/harny-ai/conformance/harny-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/harny-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/harny-ai/llms/harny-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harny-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/harny-ai/a2a/harny-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/harny-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/harny-ai/mcp/harny-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/harny-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/harny-ai/well-known/harny-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/harny-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/harny-ai/hosts/harny-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/harny-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/harny-ai/integrations/harny-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/harny-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/harny-ai/vendors/harny-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/harny-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/harny-ai/packages/harny-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/harny-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/harny-ai/packages/harny-ai-packages.yml
  title: ''
  type: Packages
  url: packages/harny-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://harny.ai/security
- group: auth
  href: https://artifacts.apis.io/harny-ai/authentication/harny-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/harny-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/harny-ai/security/harny-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harny-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://harny.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://harny.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://harny.ai/docs/memory-api/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://harny.ai/docs/memory-api/quickstart
- group: company
  title: ''
  type: Blog
  url: https://harny.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://harny.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.harny.ai/signup
- group: start
  title: ''
  type: Login
  url: https://console.harny.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://harny.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://harny.ai/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://harny.ai/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://harny.ai/status
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.harny.ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://harny.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://harny.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://harny.ai/security
created: '2026-12-24'
description: 'Harny is a Burnaby, British Columbia company that gives every customer of an app their own AI agent: a per-user memory that stays accurate as facts change, connected accounts (mail, calendar, files, notes, chat), permitted actions on those accounts and a hash-chained record of every action. Developers use the REST Memory API at api.harny.ai with a bearer app key and an X-Harny-User header, a remote MCP server at mcp.harny.ai, and Python and TypeScript SDKs with an agent harness that runs on the developer''s own model key. The stub was harvested from the MCP registry as "Harny Connected Accounts".'
image: https://harny.ai/apple-touch-icon.png
json_schemas:
- name: ActionRecordWriteRequest
  property_count: 14
  slug: harny-ai-action-record-write-request
- name: AppDetailResponse
  property_count: 22
  slug: harny-ai-app-detail-response
- name: AppResponse
  property_count: 20
  slug: harny-ai-app-response
- name: ContextAssembleResponse
  property_count: 16
  slug: harny-ai-context-assemble-response
- name: HandoffView
  property_count: 24
  slug: harny-ai-handoff-view
- name: RuntimeTokenCreateRequest
  property_count: 9
  slug: harny-ai-runtime-token-create-request
jsonld:
- class_count: 120
  name: Harny Ai Context
  property_count: 403
  slug: harny-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.harny.ai over streamable HTTP requiring an API key; 12 tools listed.
  name: Harny MCP Server
  slug: ai-harny-harness
modified: '2026-12-24'
name: Harny
nav: Providers
network: true
overview: 'Harny publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Actions API, Apps API, Billing API, and 21 more. Tagged areas include Company, AI Agents, Memory, MCP, and Connected Accounts.


  The Harny catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Harny''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 38 more developer resources.'
plans:
- name: Harny Plans Pricing
  plan_count: 3
  slug: harny-ai-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 8
  name: Harny Rate Limits
  slug: harny-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Harny API Rules
  rule_count: 55
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 13
  slug: harny-ai-rules
score:
  band: exemplar
  composite: 75.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.03
      facet: regulatory
      mean: 15.1
      score: 42.0
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 66.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.27
  coverage:
    artifact_dirs: 28
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 69.2
    discoverability: 90.0
    operational_transparency: 73.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: Harny Authentication
  slug: harny-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Harny Domain Security
  slug: harny-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Harny Vulnerability Disclosure
  slug: harny-ai-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: harny-ai-export-and-erase-user
  slug: harny-ai-export-and-erase-user
  url: https://artifacts.apis.io/harny-ai/skills/harny-ai-export-and-erase-user.md
- name: harny-ai-remember-and-recall
  slug: harny-ai-remember-and-recall
  url: https://artifacts.apis.io/harny-ai/skills/harny-ai-remember-and-recall.md
slug: harny-ai
tags:
- Company
- AI Agents
- Memory
- MCP
- Connected Accounts
- Context Engineering
- Developer Tools
- Personalization
website: https://harny.ai/
---
