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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 2
  name: Phonekit Agentic Access
  operation_count: 31
  slug: phonekit-io-agentic-access
  summary_line: 31 operations · 12 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Hosted Streamable HTTP MCP server exposing Phonekit number, message, sending, management and webhook capabilities to assistants, authenticated with OAuth authorization-code + PKCE and resource-bound t
  name: Phonekit MCP Server
  slug: phonekit-mcp
- baseURL: https://www.phonekit.io
  baseurl_source: declared
  description: The Allowance API from Phonekit, for allowance.
  name: Phonekit Allowance API
  slug: phonekit-io-allowance-api
- baseURL: https://www.phonekit.io
  baseurl_source: declared
  description: The Deliveries API from Phonekit, for deliveries.
  name: Phonekit Deliveries API
  slug: phonekit-io-deliveries-api
- baseURL: https://www.phonekit.io
  baseurl_source: declared
  description: The Inventory API from Phonekit, for inventory.
  name: Phonekit Inventory API
  slug: phonekit-io-inventory-api
- baseURL: https://www.phonekit.io
  baseurl_source: declared
  description: The Me API from Phonekit, for me.
  name: Phonekit Me API
  slug: phonekit-io-me-api
- baseURL: https://www.phonekit.io
  baseurl_source: declared
  description: The Members API from Phonekit, for members.
  name: Phonekit Members API
  slug: phonekit-io-members-api
- baseURL: https://www.phonekit.io
  baseurl_source: declared
  description: The Messages API from Phonekit, for messages.
  name: Phonekit Messages API
  slug: phonekit-io-messages-api
- baseURL: https://www.phonekit.io
  baseurl_source: declared
  description: The Number Types API from Phonekit, for number types.
  name: Phonekit Number Types API
  slug: phonekit-io-number-types-api
- baseURL: https://www.phonekit.io
  baseurl_source: declared
  description: The Numbers API from Phonekit, for numbers.
  name: Phonekit Numbers API
  slug: phonekit-io-numbers-api
- baseURL: https://www.phonekit.io
  baseurl_source: declared
  description: The Operations API from Phonekit, for operations.
  name: Phonekit Operations API
  slug: phonekit-io-operations-api
- baseURL: https://www.phonekit.io
  baseurl_source: declared
  description: The Product Numbers API from Phonekit, for product numbers.
  name: Phonekit Product Numbers API
  slug: phonekit-io-product-numbers-api
- baseURL: https://www.phonekit.io
  baseurl_source: declared
  description: The Sent Messages API from Phonekit, for sent messages.
  name: Phonekit Sent Messages API
  slug: phonekit-io-sent-messages-api
- baseURL: https://www.phonekit.io
  baseurl_source: declared
  description: The Webhooks API from Phonekit, for webhooks.
  name: Phonekit Webhooks API
  slug: phonekit-io-webhooks-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/phonekit-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/phonekit-io/agentic-access/phonekit-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/phonekit-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/phonekit-io/rate-limits/phonekit-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/phonekit-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/phonekit-io/plans/phonekit-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/phonekit-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/phonekit-io/rules/phonekit-io-rules.yml
  title: ''
  type: Spectral
  url: rules/phonekit-io-rules.yml
- group: build
  href: https://artifacts.apis.io/phonekit-io/cli/phonekit-io-cli.yml
  title: ''
  type: CLI
  url: cli/phonekit-io-cli.yml
- group: design
  href: https://artifacts.apis.io/phonekit-io/conventions/phonekit-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/phonekit-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/phonekit-io/conventions/phonekit-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/phonekit-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/phonekit-io/scopes/phonekit-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/phonekit-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/phonekit-io/errors/phonekit-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/phonekit-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/phonekit-io/errors/phonekit-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/phonekit-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/phonekit-io/conformance/phonekit-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/phonekit-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/phonekit-io/llms/phonekit-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/phonekit-io-llms.txt
- group: build
  href: https://artifacts.apis.io/phonekit-io/mcp/phonekit-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/phonekit-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/phonekit-io/mcp/phonekit-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/phonekit-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/phonekit-io/well-known/phonekit-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/phonekit-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/phonekit-io/hosts/phonekit-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/phonekit-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/phonekit-io/integrations/phonekit-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/phonekit-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/phonekit-io/vendors/phonekit-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/phonekit-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/phonekit-io/packages/phonekit-io-packages.yml
  title: ''
  type: SDKs
  url: packages/phonekit-io-packages.yml
- group: build
  href: https://artifacts.apis.io/phonekit-io/packages/phonekit-io-packages.yml
  title: ''
  type: Packages
  url: packages/phonekit-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.phonekit.io/security
- group: auth
  href: https://artifacts.apis.io/phonekit-io/authentication/phonekit-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/phonekit-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/phonekit-io/security/phonekit-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phonekit-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.phonekit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.phonekit.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.phonekit.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.phonekit.io/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.phonekit.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.phonekit.io/signup
- group: start
  title: ''
  type: Login
  url: https://www.phonekit.io/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.phonekit.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.phonekit.io/support
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.phonekit.io/privacy
created: '2026-12-25'
description: Phonekit gives companies, their test suites and their coding agents durable real US phone numbers - local Standard VoIP numbers and real SIM Mobile lines - and lets them read the SMS that arrive on them, extract verification codes and links, and send texts inside a closed loop of their own numbers. It is used for end-to-end testing of phone sign-in and two-factor flows in Playwright, Cypress and CI, and for agents that need to receive a texted code. Access is through an HTTP API, a TypeScript SDK, a CLI, a hosted OAuth MCP server and signed webhooks, with per-line grants and explicit action permissions.
image: https://www.phonekit.io/apple-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.phonekit.io over streamable HTTP requiring OAuth; 16 tools listed.
  name: Phonekit MCP server
  slug: phonekit-mcp-server
modified: '2026-12-25'
name: Phonekit
nav: Providers
network: true
overview: 'Phonekit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Allowance API, Deliveries API, Inventory API, and 10 more. Tagged areas include Company, SMS, Phone Numbers, Testing, and Two-Factor Authentication.


  The Phonekit catalog on APIs.io includes 1 Spectral governance ruleset.


  Phonekit''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 27 more developer resources.'
plans:
- name: Phonekit Plans Pricing
  plan_count: 3
  slug: phonekit-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 8
  name: Phonekit Rate Limits
  slug: phonekit-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Phonekit API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: phonekit-io-rules
scopes:
- name: Phonekit Scopes
  scope_count: 6
  slug: phonekit-io-scopes
  summary_line: 6 scopes
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.4
      facet: regulatory
      mean: 20.4
      score: 29.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.18
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 47.4
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Phonekit Authentication
  slug: phonekit-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Phonekit Domain Security
  slug: phonekit-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: phonekit-io-acquire-number
  slug: phonekit-io-acquire-number
  url: https://artifacts.apis.io/phonekit-io/skills/phonekit-io-acquire-number.md
- name: phonekit
  slug: phonekit-io-phonekit
  url: https://artifacts.apis.io/phonekit-io/skills/phonekit-io-phonekit.md
- name: phonekit-io-receive-verification-code
  slug: phonekit-io-receive-verification-code
  url: https://artifacts.apis.io/phonekit-io/skills/phonekit-io-receive-verification-code.md
- name: phonekit-io-send-closed-loop-text
  slug: phonekit-io-send-closed-loop-text
  url: https://artifacts.apis.io/phonekit-io/skills/phonekit-io-send-closed-loop-text.md
slug: phonekit-io
tags:
- Company
- SMS
- Phone Numbers
- Testing
- Two-Factor Authentication
- Verification Codes
- MCP
- Agents
- Webhook
website: https://www.phonekit.io/
---
