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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 93
  human_in_the_loop: 2
  name: HivemindOS Agentic Access
  operation_count: 152
  slug: hivemindos-app-agentic-access
  summary_line: 152 operations · 93 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: 'Remote Streamable HTTP MCP server for the SuperAgent API. Agents sign in with OAuth 2.1 (PKCE, dynamic client registration) or send a SuperAgent API key as the bearer token, then use stable tools for '
  name: HivemindOS SuperAgent MCP Server
  slug: superagent-mcp
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The API keys API from HivemindOS, for api keys.
  name: HivemindOS API keys API
  slug: hivemindos-app-api-keys-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Approvals API from HivemindOS, for approvals.
  name: HivemindOS Approvals API
  slug: hivemindos-app-approvals-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Artifacts API from HivemindOS, for artifacts.
  name: HivemindOS Artifacts API
  slug: hivemindos-app-artifacts-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Connections API from HivemindOS, for connections.
  name: HivemindOS Connections API
  slug: hivemindos-app-connections-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Credits API from HivemindOS, for credits.
  name: HivemindOS Credits API
  slug: hivemindos-app-credits-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Databases API from HivemindOS, for databases.
  name: HivemindOS Databases API
  slug: hivemindos-app-databases-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Files API from HivemindOS, for files.
  name: HivemindOS Files API
  slug: hivemindos-app-files-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Hall API from HivemindOS, for hall.
  name: HivemindOS Hall API
  slug: hivemindos-app-hall-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Launchpad API from HivemindOS, for launchpad.
  name: HivemindOS Launchpad API
  slug: hivemindos-app-launchpad-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Models API from HivemindOS, for models.
  name: HivemindOS Models API
  slug: hivemindos-app-models-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Pay per call API from HivemindOS, for pay per call.
  name: HivemindOS Pay per call API
  slug: hivemindos-app-pay-per-call-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Projects API from HivemindOS, for projects.
  name: HivemindOS Projects API
  slug: hivemindos-app-projects-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Runs API from HivemindOS, for runs.
  name: HivemindOS Runs API
  slug: hivemindos-app-runs-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Sandbox API from HivemindOS, for sandbox.
  name: HivemindOS Sandbox API
  slug: hivemindos-app-sandbox-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Services API from HivemindOS, for services.
  name: HivemindOS Services API
  slug: hivemindos-app-services-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Setup API from HivemindOS, for setup.
  name: HivemindOS Setup API
  slug: hivemindos-app-setup-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Swaps API from HivemindOS, for swaps.
  name: HivemindOS Swaps API
  slug: hivemindos-app-swaps-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Trading API from HivemindOS, for trading.
  name: HivemindOS Trading API
  slug: hivemindos-app-trading-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Usage API from HivemindOS, for usage.
  name: HivemindOS Usage API
  slug: hivemindos-app-usage-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Wallets API from HivemindOS, for wallets.
  name: HivemindOS Wallets API
  slug: hivemindos-app-wallets-api
- baseURL: https://api.hivemindos.app/v1
  baseurl_source: declared
  description: The Webhooks API from HivemindOS, for webhooks.
  name: HivemindOS Webhooks API
  slug: hivemindos-app-webhooks-api
artifact_total: 43
asyncapis:
- description: ''
  name: Hivemindos App Webhooks
  slug: hivemindos-app-webhooks
common:
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://hivemindos.app/privacy/
- group: design
  href: https://artifacts.apis.io/hivemindos-app/asyncapi/hivemindos-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hivemindos-app-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/hivemindos-app/agentic-access/hivemindos-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hivemindos-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/hivemindos-app/rate-limits/hivemindos-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hivemindos-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hivemindos-app/plans/hivemindos-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hivemindos-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hivemindos-app/rules/hivemindos-app-rules.yml
  title: ''
  type: Spectral
  url: rules/hivemindos-app-rules.yml
- group: design
  href: https://artifacts.apis.io/hivemindos-app/json-ld/hivemindos-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hivemindos-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/hivemindos-app/vocabulary/hivemindos-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hivemindos-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hivemindos-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hivemindos-app/data-model/hivemindos-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hivemindos-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/hivemindos-app/conventions/hivemindos-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hivemindos-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/hivemindos-app/conventions/hivemindos-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hivemindos-app-conventions.yml
- group: start
  href: https://artifacts.apis.io/hivemindos-app/sandbox/hivemindos-app-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hivemindos-app-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/hivemindos-app/security/hivemindos-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hivemindos-app-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://hivemindos.app/superagent-api/docs/reference#deprecation-policy
- group: design
  href: https://artifacts.apis.io/hivemindos-app/lifecycle/hivemindos-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hivemindos-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hivemindos-app/errors/hivemindos-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hivemindos-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hivemindos-app/conformance/hivemindos-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hivemindos-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hivemindos-app/llms/hivemindos-app-superagent-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hivemindos-app-superagent-api-llms.txt
- group: agent
  href: https://artifacts.apis.io/hivemindos-app/llms/hivemindos-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hivemindos-app-llms.txt
- group: build
  href: https://artifacts.apis.io/hivemindos-app/mcp/hivemindos-app-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/hivemindos-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hivemindos-app/mcp/hivemindos-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hivemindos-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/hivemindos-app/well-known/hivemindos-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hivemindos-app-security.txt
- group: auth
  href: https://artifacts.apis.io/hivemindos-app/well-known/hivemindos-app-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hivemindos-app-api-security.txt
- group: auth
  href: https://artifacts.apis.io/hivemindos-app/well-known/hivemindos-app-agents-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hivemindos-app-agents-security.txt
- group: agent
  href: https://artifacts.apis.io/hivemindos-app/well-known/hivemindos-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hivemindos-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/hivemindos-app/hosts/hivemindos-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hivemindos-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/hivemindos-app/integrations/hivemindos-app-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hivemindos-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hivemindos-app/vendors/hivemindos-app-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hivemindos-app-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://agents.hivemindos.app/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/LiamVisionary/hivemindos/releases/latest
- group: auth
  href: https://artifacts.apis.io/hivemindos-app/scopes/hivemindos-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hivemindos-app-scopes.yml
- group: auth
  href: https://artifacts.apis.io/hivemindos-app/authentication/hivemindos-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hivemindos-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hivemindos-app/security/hivemindos-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hivemindos-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hivemindos-app/security/hivemindos-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hivemindos-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hivemindos.app/
- group: docs
  title: ''
  type: Documentation
  url: https://hivemindos.app/superagent-api/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hivemindos.app/superagent-api/
- group: docs
  title: ''
  type: APIReference
  url: https://hivemindos.app/superagent-api/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://hivemindos.app/docs/for-users/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://hivemindos.app/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://hivemindos.app/chat/
- group: start
  title: ''
  type: Login
  url: https://hivemindos.app/superagent-api/console/
- group: operate
  title: ''
  type: Roadmap
  url: https://hivemindos.app/roadmap/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LiamVisionary/hivemindos
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hivemindos.app/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hivemindos.app/privacy/
- group: other
  title: ''
  type: X
  url: https://x.com/thehivemindos
- group: other
  title: ''
  type: APICatalog
  url: https://api.hivemindos.app/.well-known/api-catalog
created: '2026-12-24'
description: 'HivemindOS ("Your own hive of AI agents") runs hosted AI agents that share one memory, plus the SuperAgent API: a single key and a single Agent Credit balance for agent memory, web and onchain data, media generation, models, managed databases, managed wallets, swaps and trading, durable runs, approvals, files and signed webhooks. It is reachable over REST (OpenAPI 3.1), a remote Streamable HTTP MCP server with OAuth sign-in, a keyless sandbox, and pay-per-call over x402 in USDC on Base. The privacy policy names Rizzma Inc. as the operator of HivemindOS.'
image: https://hivemindos.app/og.png
json_schemas:
- name: ApiKeyCreate
  property_count: 10
  slug: hivemindos-app-api-key-create
- name: Capability
  property_count: 24
  slug: hivemindos-app-capability
- name: Capability2
  property_count: 24
  slug: hivemindos-app-capability2
- name: ServiceInvocation
  property_count: 10
  slug: hivemindos-app-service-invocation
- name: SetupSession
  property_count: 18
  slug: hivemindos-app-setup-session
- name: Wallet
  property_count: 9
  slug: hivemindos-app-wallet
jsonld:
- class_count: 60
  name: Hivemindos App Context
  property_count: 242
  slug: hivemindos-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.hivemindos.app over streamable HTTP requiring OAuth; 9 tools listed.
  name: HivemindOS MCP Server
  slug: hivemindos-superagent
modified: '2026-12-24'
name: HivemindOS
nav: Providers
network: true
overview: 'HivemindOS publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including API keys API, Approvals API, Artifacts API, and 19 more. Tagged areas include Company, AI Agents, Agent Memory, MCP, and x402.


  The HivemindOS catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  HivemindOS''s developer surface includes sandbox, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 42 more developer resources.'
plans:
- name: HivemindOS Plans Pricing
  plan_count: 6
  slug: hivemindos-app-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: HivemindOS Rate Limits
  slug: hivemindos-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: HivemindOS API Rules
  rule_count: 65
  severity_counts:
    error: 49
    hint: 0
    info: 4
    warn: 12
  slug: hivemindos-app-rules
scopes:
- name: HivemindOS Scopes
  scope_count: 29
  slug: hivemindos-app-scopes
  summary_line: 29 scopes · authorizationCode
score:
  band: exemplar
  composite: 69.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.26
      facet: regulatory
      mean: 19.5
      score: 41.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.9
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 75.8
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 90.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 41.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: HivemindOS Authentication
  slug: hivemindos-app-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: HivemindOS Domain Security
  slug: hivemindos-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HivemindOS Vulnerability Disclosure
  slug: hivemindos-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: hivemindos-app-delegate-child-key
  slug: hivemindos-app-delegate-child-key
  url: https://artifacts.apis.io/hivemindos-app/skills/hivemindos-app-delegate-child-key.md
- name: hivemindos-app-durable-run-with-webhook
  slug: hivemindos-app-durable-run-with-webhook
  url: https://artifacts.apis.io/hivemindos-app/skills/hivemindos-app-durable-run-with-webhook.md
- name: hivemindos-app-price-and-invoke-service
  slug: hivemindos-app-price-and-invoke-service
  url: https://artifacts.apis.io/hivemindos-app/skills/hivemindos-app-price-and-invoke-service.md
- name: hivemindos-app-wallet-send-with-approval
  slug: hivemindos-app-wallet-send-with-approval
  url: https://artifacts.apis.io/hivemindos-app/skills/hivemindos-app-wallet-send-with-approval.md
slug: hivemindos-app
tags:
- Company
- AI Agents
- Agent Memory
- MCP
- x402
- Wallets
- Web Data
- Media Generation
website: https://hivemindos.app/
---
