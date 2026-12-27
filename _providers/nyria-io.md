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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Nyria Agentic Access
  operation_count: 5
  slug: nyria-io-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- description: Hosted Model Context Protocol server that lets an agent preview and send trade alerts to a Nyria strategy and read its bots, orders and positions. Streamable HTTP with the strategy token as a bearer c
  name: Nyria MCP Server
  slug: nyria-mcp
- baseURL: https://api.nyria.io/v1
  baseurl_source: declared
  description: Send a trade alert to the strategy.
  name: Nyria Alerts API
  slug: nyria-io-alerts-api
- baseURL: https://api.nyria.io/v1
  baseurl_source: declared
  description: Recent orders and the fill state of one order.
  name: Nyria Orders API
  slug: nyria-io-orders-api
- baseURL: https://api.nyria.io/v1
  baseurl_source: declared
  description: Open positions on the accounts that run the strategy.
  name: Nyria Positions API
  slug: nyria-io-positions-api
- baseURL: https://api.nyria.io/v1
  baseurl_source: declared
  description: Receive an alert from TradingView or any HTTP sender.
  name: Nyria Webhook API
  slug: nyria-io-webhook-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/nyria-io/agentic-access/nyria-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nyria-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/nyria-io/rate-limits/nyria-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nyria-io-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/nyria-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/nyria-io/cli/nyria-io-cli.yml
  title: ''
  type: CLI
  url: cli/nyria-io-cli.yml
- group: design
  href: https://artifacts.apis.io/nyria-io/conventions/nyria-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nyria-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/nyria-io/conventions/nyria-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nyria-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/nyria-io/lifecycle/nyria-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nyria-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nyria-io/errors/nyria-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/nyria-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/nyria-io/errors/nyria-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nyria-io-problem-types.yml
- group: other
  href: https://artifacts.apis.io/nyria-io/overlays/nyria-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nyria-io-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/nyria-io/integrations/nyria-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nyria-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/nyria-io/packages/nyria-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nyria-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nyria-io/packages/nyria-io-packages.yml
  title: ''
  type: Packages
  url: packages/nyria-io-packages.yml
- group: agent
  href: https://artifacts.apis.io/nyria-io/mcp/nyria-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nyria-io-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/nyria-io/plans/nyria-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nyria-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nyria-io/rules/nyria-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nyria-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nyria-io/json-ld/nyria-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nyria-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nyria-io/vocabulary/nyria-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nyria-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nyria-io/data-model/nyria-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nyria-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nyria-io/changelog/nyria-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nyria-io-changelog.yml
- group: start
  href: https://artifacts.apis.io/nyria-io/sandbox/nyria-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nyria-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/nyria-io/authentication/nyria-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nyria-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/nyria-io/conformance/nyria-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nyria-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nyria-io/llms/nyria-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nyria-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/nyria-io/well-known/nyria-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nyria-io-security.txt
- group: auth
  href: https://artifacts.apis.io/nyria-io/well-known/nyria-io-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nyria-io-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/nyria-io/well-known/nyria-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nyria-io-app-security.txt
- group: auth
  href: https://artifacts.apis.io/nyria-io/well-known/nyria-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nyria-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/nyria-io/well-known/nyria-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nyria-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nyria-io/hosts/nyria-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nyria-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/nyria-io/vendors/nyria-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nyria-io-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://nyria.io/signals/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nyria.io/terms
- group: operate
  title: ''
  type: Support
  url: https://nyria.io/support
- group: auth
  title: ''
  type: Security
  url: https://nyria.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nyria.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://nyria.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://nyria.io/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://nyria.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nyria.io/quick-start
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nyria.io/developers
- group: auth
  href: https://artifacts.apis.io/nyria-io/security/nyria-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nyria-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nyria-io/security/nyria-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nyria-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nyria.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nyria.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nyria.io/rest-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nyria-LLC
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nyria.io
- group: start
  title: ''
  type: SignUp
  url: https://app.nyria.io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nyria.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://nyria.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://nyria.io/privacy
created: '2026-12-09'
description: Nyria turns trade alerts from TradingView, TrendSpider, Discord, Telegram, webhooks and AI agents into orders in the user's own brokerage or crypto exchange account, with a free paper account to test first. Developers send alerts and read positions, orders and fills through a REST API at https://api.nyria.io/v1, an inbound alert webhook, and a hosted MCP server, all with one token per strategy.
image: https://nyria.io/opengraph-image?24622e474356ca3c
json_schemas:
- name: AlertRequest
  property_count: 1
  slug: nyria-io-alert-request
- name: AlertResult
  property_count: 4
  slug: nyria-io-alert-result
- name: OrderStatusResponse
  property_count: 2
  slug: nyria-io-order-status-response
- name: PositionsResponse
  property_count: 1
  slug: nyria-io-positions-response
- name: WebhookAlert
  property_count: 20
  slug: nyria-io-webhook-alert
- name: WebhookReply
  property_count: 0
  slug: nyria-io-webhook-reply
jsonld:
- class_count: 18
  name: Nyria Io Context
  property_count: 55
  slug: nyria-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.nyria.io over streamable HTTP requiring an API key; 8 tools listed.
  name: io.github.Nyria-LLC/nyria
  slug: io-github-nyria-llc-nyria
modified: '2026-12-24'
name: Nyria
nav: Providers
network: true
overview: 'Nyria publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Alerts API, Orders API, Positions API, and 2 more. Tagged areas include Company, Trading, Automation, Alerts, and Brokerage.


  The Nyria catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nyria''s developer surface includes CLI, changelog, sandbox, authentication, support, pricing, getting-started guide, and 45 more developer resources.'
plans:
- name: Nyria Plans Pricing
  plan_count: 6
  slug: nyria-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 4
  name: Nyria Rate Limits
  slug: nyria-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Nyria API Rules
  rule_count: 71
  severity_counts:
    error: 66
    hint: 0
    info: 2
    warn: 3
  slug: nyria-io-rules
score:
  band: exemplar
  composite: 71.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 20.6
      score: 47.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.73
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 27.8
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 78.5
    discoverability: 86.7
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 47.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nyria Authentication
  slug: nyria-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Nyria Domain Security
  slug: nyria-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Nyria Vulnerability Disclosure
  slug: nyria-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: nyria-io-deliver-webhook-alerts
  slug: nyria-io-deliver-webhook-alerts
  url: https://artifacts.apis.io/nyria-io/skills/nyria-io-deliver-webhook-alerts.md
- name: nyria-io-review-positions-and-orders
  slug: nyria-io-review-positions-and-orders
  url: https://artifacts.apis.io/nyria-io/skills/nyria-io-review-positions-and-orders.md
- name: nyria-io-send-and-track-alert
  slug: nyria-io-send-and-track-alert
  url: https://artifacts.apis.io/nyria-io/skills/nyria-io-send-and-track-alert.md
slug: nyria-io
tags:
- Company
- Trading
- Automation
- Alerts
- Brokerage
website: https://nyria.io
---
