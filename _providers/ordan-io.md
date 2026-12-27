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
    event_surface_described: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 83
  human_in_the_loop: 13
  name: ORDan Agentic Access
  operation_count: 132
  slug: ordan-io-agentic-access
  summary_line: 132 operations · 83 acting · 13 human-in-the-loop
api_count: 2
apis:
- description: 'Model Context Protocol access to ORDan for AI assistants: a hosted Streamable HTTP connector at mcp.ordan.io/mcp secured with OAuth 2.1 (dynamic registration, PKCE) exposing read tools plus call tools'
  name: ORDan MCP Server
  slug: ordan-mcp
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The Agents API from ORDan, for agents.
  name: ORDan Agents API
  slug: ordan-io-agents-api
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The API keys API from ORDan, for api keys.
  name: ORDan API keys API
  slug: ordan-io-api-keys-api
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The Approvals API from ORDan, for approvals.
  name: ORDan Approvals API
  slug: ordan-io-approvals-api
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The Auth API from ORDan, for auth.
  name: ORDan Auth API
  slug: ordan-io-auth-api
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The Billing API from ORDan, for billing.
  name: ORDan Billing API
  slug: ordan-io-billing-api
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The Calls API from ORDan, for calls.
  name: ORDan Calls API
  slug: ordan-io-calls-api
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The Credentials API from ORDan, for credentials.
  name: ORDan Credentials API
  slug: ordan-io-credentials-api
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The Device flow API from ORDan, for device flow.
  name: ORDan Device flow API
  slug: ordan-io-device-flow-api
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The Grants API from ORDan, for grants.
  name: ORDan Grants API
  slug: ordan-io-grants-api
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The Lines API from ORDan, for lines.
  name: ORDan Lines API
  slug: ordan-io-lines-api
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The Members API from ORDan, for members.
  name: ORDan Members API
  slug: ordan-io-members-api
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The Messages API from ORDan, for messages.
  name: ORDan Messages API
  slug: ordan-io-messages-api
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The Messaging registration API from ORDan, for messaging registration.
  name: ORDan Messaging registration API
  slug: ordan-io-messaging-registration-api
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The Organizations API from ORDan, for organizations.
  name: ORDan Organizations API
  slug: ordan-io-organizations-api
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The Policies API from ORDan, for policies.
  name: ORDan Policies API
  slug: ordan-io-policies-api
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The Projects API from ORDan, for projects.
  name: ORDan Projects API
  slug: ordan-io-projects-api
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The Purchases API from ORDan, for purchases.
  name: ORDan Purchases API
  slug: ordan-io-purchases-api
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The Usage API from ORDan, for usage.
  name: ORDan Usage API
  slug: ordan-io-usage-api
- baseURL: https://api.ordan.io
  baseurl_source: declared
  description: The Webhooks API from ORDan, for webhooks.
  name: ORDan Webhooks API
  slug: ordan-io-webhooks-api
artifact_total: 40
asyncapis:
- description: ''
  name: Ordan Io Webhooks
  slug: ordan-io-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.ordan.io`;
- group: agent
  href: https://artifacts.apis.io/ordan-io/agentic-access/ordan-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ordan-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ordan-io/rate-limits/ordan-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ordan-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ordan-io/plans/ordan-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ordan-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ordan-io/rules/ordan-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ordan-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ordan-io/json-ld/ordan-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ordan-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ordan-io/vocabulary/ordan-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ordan-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ordan-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ordan-io/asyncapi/ordan-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ordan-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ordan-io/data-model/ordan-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ordan-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/ordan-io/cli/ordan-io-cli.yml
  title: ''
  type: CLI
  url: cli/ordan-io-cli.yml
- group: design
  href: https://artifacts.apis.io/ordan-io/conventions/ordan-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ordan-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/ordan-io/conventions/ordan-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ordan-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ordan-io/scopes/ordan-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ordan-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/ordan-io/lifecycle/ordan-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ordan-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ordan-io/errors/ordan-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ordan-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ordan-io/errors/ordan-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ordan-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ordan-io/conformance/ordan-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ordan-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ordan-io/llms/ordan-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ordan-io-llms.txt
- group: build
  href: https://artifacts.apis.io/ordan-io/mcp/ordan-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ordan-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ordan-io/mcp/ordan-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ordan-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ordan-io/well-known/ordan-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ordan-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ordan-io/hosts/ordan-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ordan-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ordan-io/vendors/ordan-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ordan-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/ordan-io/packages/ordan-io-packages.yml
  title: ''
  type: SDKs
  url: packages/ordan-io-packages.yml
- group: build
  href: https://artifacts.apis.io/ordan-io/packages/ordan-io-packages.yml
  title: ''
  type: Packages
  url: packages/ordan-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/ordan-io/authentication/ordan-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ordan-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://ordan.io/
- group: auth
  href: https://artifacts.apis.io/ordan-io/security/ordan-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ordan-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://ordan.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ordan.io/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://ordan.io/docs/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://app.ordan.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.ordan.io/login
- group: commercial
  title: ''
  type: Pricing
  url: https://ordan.io/llms-full.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ordan.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ordan.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://ordan.io/privacy#runtimes-subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ordan.io/privacy#rights
created: '2026-12-25'
description: 'ORDan (operated by Neuromorph Systems, LLC) is communications infrastructure for autonomous AI agents: dedicated US phone numbers (Lines), outbound and inbound voice calls with DTMF, recording and transfers, SMS and 10DLC messaging registration, human-delegated permissions through grants and pinned policies, owner approvals, spend limits and an auditable usage ledger, all through one REST API at api.ordan.io. It ships Node and Python SDKs, a CLI, a local stdio MCP server listed in the MCP Registry and a hosted OAuth MCP connector at mcp.ordan.io.'
image: https://ordan.io/og.png
json_schemas:
- name: Billing
  property_count: 11
  slug: ordan-io-billing
- name: Call
  property_count: 25
  slug: ordan-io-call
- name: Line
  property_count: 13
  slug: ordan-io-line
- name: Message
  property_count: 14
  slug: ordan-io-message
- name: PolicyRules
  property_count: 6
  slug: ordan-io-policy-rules
- name: PriceList
  property_count: 13
  slug: ordan-io-price-list
jsonld:
- class_count: 38
  name: Ordan Io Context
  property_count: 153
  slug: ordan-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ordan.io requiring OAuth; 28 tools listed.
  name: ORDan MCP Server
  slug: ordan-mcp-server
modified: '2026-12-25'
name: ORDan
nav: Providers
network: true
overview: 'ORDan publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Agents API, API keys API, Approvals API, and 17 more. Tagged areas include Company, AI Agents, Telephony, Voice, and SMS.


  The ORDan catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ORDan''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, signup flow, pricing, and 32 more developer resources.'
plans:
- name: ORDan Plans Pricing
  plan_count: 3
  slug: ordan-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: ORDan Rate Limits
  slug: ordan-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: ORDan API Rules
  rule_count: 53
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 3
  slug: ordan-io-rules
scopes:
- name: ORDan Scopes
  scope_count: 35
  slug: ordan-io-scopes
  summary_line: 35 scopes
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 20.4
      score: 31.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.92
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.9
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 26.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ORDan Authentication
  slug: ordan-io-authentication
  summary_line: http/apiKey/oauth2 · 5 schemes
- kind: domain-security
  name: ORDan Domain Security
  slug: ordan-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: place-an-agent-call
  slug: ordan-io-place-an-agent-call
  url: https://artifacts.apis.io/ordan-io/skills/ordan-io-place-an-agent-call.md
- name: provision-a-line
  slug: ordan-io-provision-a-line
  url: https://artifacts.apis.io/ordan-io/skills/ordan-io-provision-a-line.md
- name: receive-signed-events
  slug: ordan-io-receive-signed-events
  url: https://artifacts.apis.io/ordan-io/skills/ordan-io-receive-signed-events.md
- name: send-an-sms
  slug: ordan-io-send-an-sms
  url: https://artifacts.apis.io/ordan-io/skills/ordan-io-send-an-sms.md
slug: ordan-io
tags:
- Company
- AI Agents
- Telephony
- Voice
- SMS
- Phone Numbers
- MCP
- Communications
website: https://ordan.io/
---
