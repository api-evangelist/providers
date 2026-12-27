---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: verified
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
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Agent Messenger Agentic Access
  operation_count: 25
  slug: messengeragent-dev-agentic-access
  summary_line: 25 operations · 14 acting
api_count: 1
apis:
- description: Remote Model Context Protocol server with OAuth sign-in that connects AI agents (Claude, ChatGPT, Cursor, Codex) to a WhatsApp number, as documented on the agents page.
  name: Agent Messenger MCP Server
  slug: agent-messenger-mcp
- baseURL: https://messengeragent.dev/
  baseurl_source: declared
  description: The Account setup API from Agent Messenger, for account setup.
  name: Agent Messenger Account setup API
  slug: messengeragent-dev-account-setup-api
- baseURL: https://messengeragent.dev/
  baseurl_source: declared
  description: The Accounts API from Agent Messenger, for accounts.
  name: Agent Messenger Accounts API
  slug: messengeragent-dev-accounts-api
- baseURL: https://messengeragent.dev/
  baseurl_source: declared
  description: The Contacts API from Agent Messenger, for contacts.
  name: Agent Messenger Contacts API
  slug: messengeragent-dev-contacts-api
- baseURL: https://messengeragent.dev/
  baseurl_source: declared
  description: The Conversations API from Agent Messenger, for conversations.
  name: Agent Messenger Conversations API
  slug: messengeragent-dev-conversations-api
- baseURL: https://messengeragent.dev/
  baseurl_source: declared
  description: The Embedding API from Agent Messenger, for embedding.
  name: Agent Messenger Embedding API
  slug: messengeragent-dev-embedding-api
- baseURL: https://messengeragent.dev/
  baseurl_source: declared
  description: The Messages API from Agent Messenger, for messages.
  name: Agent Messenger Messages API
  slug: messengeragent-dev-messages-api
- baseURL: https://messengeragent.dev/
  baseurl_source: declared
  description: The Webhooks API from Agent Messenger, for webhooks.
  name: Agent Messenger Webhooks API
  slug: messengeragent-dev-webhooks-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/messengeragent-dev/agentic-access/messengeragent-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/messengeragent-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/messengeragent-dev/rate-limits/messengeragent-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/messengeragent-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/messengeragent-dev/plans/messengeragent-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/messengeragent-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/messengeragent-dev/rules/messengeragent-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/messengeragent-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/messengeragent-dev/json-ld/messengeragent-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/messengeragent-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/messengeragent-dev/vocabulary/messengeragent-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/messengeragent-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/messengeragent-dev/data-model/messengeragent-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/messengeragent-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/messengeragent-dev/components/messengeragent-dev-components.yml
  title: ''
  type: Components
  url: components/messengeragent-dev-components.yml
- group: design
  href: https://artifacts.apis.io/messengeragent-dev/conventions/messengeragent-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/messengeragent-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/messengeragent-dev/conventions/messengeragent-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/messengeragent-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/messengeragent-dev/authentication/messengeragent-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/messengeragent-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/messengeragent-dev/scopes/messengeragent-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/messengeragent-dev-scopes.yml
- group: operate
  href: https://artifacts.apis.io/messengeragent-dev/lifecycle/messengeragent-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/messengeragent-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/messengeragent-dev/lifecycle/messengeragent-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/messengeragent-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/messengeragent-dev/errors/messengeragent-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/messengeragent-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/messengeragent-dev/conformance/messengeragent-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/messengeragent-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/messengeragent-dev/overlays/messengeragent-dev-operationids-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/messengeragent-dev-operationids-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/messengeragent-dev/well-known/messengeragent-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/messengeragent-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/messengeragent-dev/hosts/messengeragent-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/messengeragent-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/messengeragent-dev/integrations/messengeragent-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/messengeragent-dev-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/messengeragent-dev/security/messengeragent-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/messengeragent-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://messengeragent.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://messengeragent.dev/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://messengeragent.dev/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://messengeragent.dev/agents
- group: company
  title: ''
  type: Blog
  url: https://messengeragent.dev/blog
- group: operate
  title: ''
  type: Support
  url: https://messengeragent.dev/support
- group: commercial
  title: ''
  type: Pricing
  url: https://messengeragent.dev/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://messengeragent.dev/login?mode=register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://messengeragent.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://messengeragent.dev/privacy
- group: company
  title: ''
  type: About
  url: https://messengeragent.dev/about
created: '2026-12-24'
description: Agent Messenger (messengeragent.dev) lets you chat on WhatsApp, Telegram, Facebook Messenger and LinkedIn from one dashboard, and connect an AI agent such as Claude, ChatGPT, Cursor or Codex to a real WhatsApp number over the Model Context Protocol (remote MCP server with OAuth sign-in). Agents can read, search and, when allowed, send messages under read, manage and send scopes, with every read recorded on an audit log. A REST API at https://messengeragent.dev/api/v1 with an OpenAPI description, webhooks and an embeddable chat covers the same channels for developers.
image: https://messengeragent.dev/og-image.png
json_schemas:
- name: ApiCreateAccountRequest
  property_count: 5
  slug: messengeragent-dev-api-create-account-request
- name: ApiEmbed
  property_count: 3
  slug: messengeragent-dev-api-embed
- name: ApiSendResult
  property_count: 3
  slug: messengeragent-dev-api-send-result
- name: ApiSetWebhookRequest
  property_count: 3
  slug: messengeragent-dev-api-set-webhook-request
- name: ApiStartAuthenticationRequest
  property_count: 5
  slug: messengeragent-dev-api-start-authentication-request
- name: ApiWebhookStatus
  property_count: 7
  slug: messengeragent-dev-api-webhook-status
jsonld:
- class_count: 33
  name: Messengeragent Dev Context
  property_count: 88
  slug: messengeragent-dev-context
layout: provider
modified: '2026-12-24'
name: Agent Messenger
nav: Providers
network: true
overview: 'Agent Messenger publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account setup API, Accounts API, Contacts API, and 5 more. Tagged areas include Company, Messaging, WhatsApp, Telegram, and LinkedIn.


  The Agent Messenger catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Agent Messenger''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, pricing, and 25 more developer resources.'
plans:
- name: Agent Messenger Plans Pricing
  plan_count: 4
  slug: messengeragent-dev-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: Agent Messenger Rate Limits
  slug: messengeragent-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Agent Messenger API Rules
  rule_count: 54
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 5
  slug: messengeragent-dev-rules
scopes:
- name: Agent Messenger Scopes
  scope_count: 3
  slug: messengeragent-dev-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.62
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 70.7
    developer_ergonomics: 46.5
    discoverability: 68.3
    operational_transparency: 35.7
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
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Agent Messenger Authentication
  slug: messengeragent-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Agent Messenger Domain Security
  slug: messengeragent-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: messengeragent-dev
tags:
- Company
- Messaging
- WhatsApp
- Telegram
- LinkedIn
- Facebook Messenger
- MCP
- AI Agents
- Chat
website: https://messengeragent.dev/
---
