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
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 65.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: mxgate Agentic Access
  operation_count: 35
  slug: mxgate-io-agentic-access
  summary_line: 35 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.mxgate.io
  baseurl_source: declared
  description: Create an account and read its plan, limits and usage.
  name: mxgate Account API
  slug: mxgate-io-account-api
- baseURL: https://api.mxgate.io
  baseurl_source: declared
  description: Addresses at a domain and the mailboxes they forward to.
  name: mxgate Aliases API
  slug: mxgate-io-aliases-api
- baseURL: https://api.mxgate.io
  baseurl_source: declared
  description: Links for a person to pay for the paid plan and to manage the subscription.
  name: mxgate Billing API
  slug: mxgate-io-billing-api
- baseURL: https://api.mxgate.io
  baseurl_source: declared
  description: The apps that the owner connected through OAuth, for the hosted MCP server at /mcp.
  name: mxgate Connected apps API
  slug: mxgate-io-connected-apps-api
- baseURL: https://api.mxgate.io
  baseurl_source: declared
  description: The mailboxes you forward to; each one must confirm before it gets mail.
  name: mxgate Destinations API
  slug: mxgate-io-destinations-api
- baseURL: https://api.mxgate.io
  baseurl_source: declared
  description: Add a domain, get the DNS records to publish, and check them.
  name: mxgate Domains API
  slug: mxgate-io-domains-api
- baseURL: https://api.mxgate.io
  baseurl_source: declared
  description: List, recover and replace the API keys of the account.
  name: mxgate Keys API
  slug: mxgate-io-keys-api
- baseURL: https://api.mxgate.io
  baseurl_source: declared
  description: One row for each message, with what the other server answered.
  name: mxgate Logs API
  slug: mxgate-io-logs-api
- baseURL: https://api.mxgate.io
  baseurl_source: declared
  description: An email digest and a signed webhook for mail that failed.
  name: mxgate Notifications API
  slug: mxgate-io-notifications-api
- baseURL: https://api.mxgate.io
  baseurl_source: declared
  description: Send one plain-text message with one API call.
  name: mxgate Send API
  slug: mxgate-io-send-api
- baseURL: https://api.mxgate.io
  baseurl_source: declared
  description: SMTP logins that send mail as addresses at a domain.
  name: mxgate Send As API
  slug: mxgate-io-send-as-api
- baseURL: https://api.mxgate.io
  baseurl_source: declared
  description: Sign in to the web dashboard with a code that is mailed to the account address.
  name: mxgate Sign In API
  slug: mxgate-io-sign-in-api
- baseURL: https://api.mxgate.io
  baseurl_source: declared
  description: The list of endpoints and the health of the service.
  name: mxgate Status API
  slug: mxgate-io-status-api
artifact_total: 32
asyncapis:
- description: ''
  name: Mxgate Io Webhooks
  slug: mxgate-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/mxgate-io/agentic-access/mxgate-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mxgate-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mxgate-io/rate-limits/mxgate-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mxgate-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mxgate-io/plans/mxgate-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mxgate-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mxgate-io/rules/mxgate-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mxgate-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mxgate-io/json-ld/mxgate-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mxgate-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/mxgate-io/vocabulary/mxgate-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mxgate-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mxgate-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mxgate-io/asyncapi/mxgate-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mxgate-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mxgate-io/data-model/mxgate-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mxgate-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/mxgate-io/cli/mxgate-io-cli.yml
  title: ''
  type: CLI
  url: cli/mxgate-io-cli.yml
- group: design
  href: https://artifacts.apis.io/mxgate-io/conventions/mxgate-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mxgate-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/mxgate-io/conventions/mxgate-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mxgate-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mxgate-io/security/mxgate-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mxgate-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/mxgate-io/lifecycle/mxgate-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mxgate-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mxgate-io/errors/mxgate-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mxgate-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mxgate-io/conformance/mxgate-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mxgate-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/mxgate-io/overlays/mxgate-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mxgate-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mxgate-io/llms/mxgate-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mxgate-io-llms.txt
- group: build
  href: https://artifacts.apis.io/mxgate-io/mcp/mxgate-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mxgate-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mxgate-io/mcp/mxgate-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mxgate-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mxgate-io/well-known/mxgate-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mxgate-io-security.txt
- group: agent
  href: https://artifacts.apis.io/mxgate-io/well-known/mxgate-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mxgate-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mxgate-io/hosts/mxgate-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mxgate-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mxgate-io/integrations/mxgate-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mxgate-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mxgate-io/vendors/mxgate-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mxgate-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/mxgate-io/packages/mxgate-io-packages.yml
  title: ''
  type: SDKs
  url: packages/mxgate-io-packages.yml
- group: build
  href: https://artifacts.apis.io/mxgate-io/packages/mxgate-io-packages.yml
  title: ''
  type: Packages
  url: packages/mxgate-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/mxgate-io/authentication/mxgate-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mxgate-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://mxgate.io/
- group: docs
  title: ''
  type: Documentation
  url: https://mxgate.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://mxgate.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://mxgate.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://mxgate.io/docs/plans
- group: operate
  title: ''
  type: StatusPage
  url: https://mxgate.io/status
- group: start
  title: ''
  type: Login
  url: https://mxgate.io/login
- group: operate
  title: ''
  type: Support
  url: https://mxgate.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mxgate.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mxgate.io/terms#privacy
- group: company
  title: ''
  type: About
  url: https://mxgate.io/about
- group: auth
  href: https://artifacts.apis.io/mxgate-io/security/mxgate-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mxgate-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mxgate-io/security/mxgate-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mxgate-io-domain-security.yml
created: '2026-12-25'
description: mxgate is an email forwarding and send-as service for domains you own, built so a developer or an AI agent can set it up in one command. It receives mail for added domains and forwards it to confirmed mailboxes, sends mail as addresses at those domains via SMTP or an HTTP API call, writes and checks the DNS records (MX, DKIM, DMARC) at Cloudflare, Vercel or Porkbun, and keeps a log row for every message. Every action is available through the HTTP API, a CLI, TypeScript and Python clients, an MCP server and a dashboard, with a free plan. The service is run by Andrew Chemerynskiy.
image: https://mxgate.io/og.png
json_schemas:
- name: AccountView
  property_count: 9
  slug: mxgate-io-account-view
- name: IndexResponse
  property_count: 12
  slug: mxgate-io-index-response
- name: NotificationSettingsView
  property_count: 7
  slug: mxgate-io-notification-settings-view
- name: SendRequest
  property_count: 12
  slug: mxgate-io-send-request
- name: SendResponse
  property_count: 8
  slug: mxgate-io-send-response
- name: StatusView
  property_count: 6
  slug: mxgate-io-status-view
jsonld:
- class_count: 56
  name: Mxgate Io Context
  property_count: 145
  slug: mxgate-io-context
layout: provider
mcp_servers:
- description: Official mxgate MCP server. A hosted Streamable HTTP server at https://api.mxgate.io/mcp (22 tools, OAuth or API key) and a local stdio server shipped in the mxgate npm package (all 27 tools, includin
  name: mxgate MCP server
  slug: mxgate-mcp-server
modified: '2026-12-25'
name: mxgate
nav: Providers
network: true
overview: 'mxgate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Aliases API, Billing API, and 10 more. Tagged areas include Company, Email, Email Forwarding, DNS, and Transactional Email.


  The mxgate catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  mxgate''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, support, and 34 more developer resources.'
plans:
- name: mxgate Plans Pricing
  plan_count: 2
  slug: mxgate-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 7
  name: mxgate Rate Limits
  slug: mxgate-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: mxgate API Rules
  rule_count: 64
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 11
  slug: mxgate-io-rules
score:
  band: exemplar
  composite: 72.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 64.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.52
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 83.3
    developer_ergonomics: 62.2
    discoverability: 85.0
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: mxgate Authentication
  slug: mxgate-io-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: mxgate Domain Security
  slug: mxgate-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: mxgate Vulnerability Disclosure
  slug: mxgate-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: monitor-delivery-failures
  slug: mxgate-io-monitor-delivery-failures
  url: https://artifacts.apis.io/mxgate-io/skills/mxgate-io-monitor-delivery-failures.md
- name: send-as-your-domain
  slug: mxgate-io-send-as-your-domain
  url: https://artifacts.apis.io/mxgate-io/skills/mxgate-io-send-as-your-domain.md
- name: set-up-email-forwarding
  slug: mxgate-io-set-up-email-forwarding
  url: https://artifacts.apis.io/mxgate-io/skills/mxgate-io-set-up-email-forwarding.md
slug: mxgate-io
tags:
- Company
- Email
- Email Forwarding
- DNS
- Transactional Email
- MCP
- AI Agents
- Developer Tools
website: https://mxgate.io/
---
