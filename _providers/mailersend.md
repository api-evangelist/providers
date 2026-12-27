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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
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
  score: 57.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: MailerSend Agentic Access
  operation_count: 16
  slug: mailersend-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 1
apis:
- description: MailerSend API v1 provides RESTful endpoints for sending emails (single, bulk, scheduled), templates, domains, recipients, suppression lists, webhooks, analytics, SMS, and inbound routing.
  name: MailerSend API
  slug: mailersend-api
- baseURL: https://api.mailersend.com/v1
  baseurl_source: declared
  description: The Bulk Email API from MailerSend — 2 operation(s) for bulk email.
  name: MailerSend Bulk Email API
  phrasing_intents:
  - id: sendBulkEmail
    intent: Send a bulk email
    question: How do I send a batch of up to 500 emails in one request?
  - id: getBulkEmailStatus
    intent: Check a bulk email send status
    question: Has my bulk email send finished?
  phrasing_ops: 2
  slug: mailersend-bulk-email-api
- baseURL: https://api.mailersend.com/v1
  baseurl_source: declared
  description: The Domains API from MailerSend — 2 operation(s) for domains.
  name: MailerSend Domains API
  phrasing_intents:
  - id: listDomains
    intent: List sending domains
    question: Which domains have I added for sending emails?
  - id: addDomain
    intent: Add a sending domain
    question: How do I add a new domain for sending emails?
  - id: getDomain
    intent: Get a sending domain
    question: What are the settings of one domain?
  phrasing_ops: 3
  slug: mailersend-domains-api
- baseURL: https://api.mailersend.com/v1
  baseurl_source: declared
  description: The Email API from MailerSend — 1 operation(s) for email.
  name: MailerSend Email API
  phrasing_intents:
  - id: sendEmail
    intent: Send a transactional email
    question: How do I send a single transactional email to a recipient?
  phrasing_ops: 1
  slug: mailersend-email-api
- baseURL: https://api.mailersend.com/v1
  baseurl_source: declared
  description: The Messages API from MailerSend — 2 operation(s) for messages.
  name: MailerSend Messages API
  phrasing_intents:
  - id: listMessages
    intent: List sent messages
    question: Which messages have I sent through MailerSend?
  - id: getMessage
    intent: Get a sent message
    question: How do I look up one sent message by its ID?
  phrasing_ops: 2
  slug: mailersend-messages-api
- baseURL: https://api.mailersend.com/v1
  baseurl_source: declared
  description: The Sender Identities API from MailerSend — 1 operation(s) for sender identities.
  name: MailerSend Sender Identities API
  phrasing_intents:
  - id: listIdentities
    intent: List sender identities
    question: Which sender identities have I set up for sending emails?
  - id: createIdentity
    intent: Create a sender identity
    question: How do I add a new sender identity for sending emails?
  phrasing_ops: 2
  slug: mailersend-sender-identities-api
- baseURL: https://api.mailersend.com/v1
  baseurl_source: declared
  description: The Templates API from MailerSend — 2 operation(s) for templates.
  name: MailerSend Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List email templates
    question: What email templates do I have in MailerSend?
  - id: getTemplate
    intent: Get an email template
    question: How do I fetch one email template by its ID?
  - id: deleteTemplate
    intent: Delete an email template
    question: How do I delete an email template?
  phrasing_ops: 3
  slug: mailersend-templates-api
- baseURL: https://api.mailersend.com/v1
  baseurl_source: declared
  description: The Webhooks API from MailerSend — 2 operation(s) for webhooks.
  name: MailerSend Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are set up on my MailerSend account?
  - id: createWebhook
    intent: Create a webhook
    question: How do I send MailerSend events to my own URL?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  phrasing_ops: 3
  slug: mailersend-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Mailersend Webhooks
  slug: mailersend-webhooks
collections:
- collection_type: open
  name: MailerSend Bulk Email API
  slug: open-mailersend-bulk-email-api
- collection_type: open
  name: MailerSend Bulk Email Domains API
  slug: open-mailersend-domains-api
- collection_type: open
  name: MailerSend Bulk Email API
  slug: open-mailersend-email-api
- collection_type: open
  name: MailerSend Bulk Email Messages API
  slug: open-mailersend-messages-api
- collection_type: open
  name: MailerSend Bulk Email Sender Identities API
  slug: open-mailersend-sender-identities-api
- collection_type: open
  name: MailerSend Bulk Email Templates API
  slug: open-mailersend-templates-api
- collection_type: open
  name: MailerSend Bulk Email Webhooks API
  slug: open-mailersend-webhooks-api
- collection_type: open
  name: MailerSend API
  slug: open-mailersend
common:
- group: other
  href: https://artifacts.apis.io/mailersend/capabilities/mailersend-capability-edges.yml
  title: MailerSend Business Capability Map
  type: CapabilityMap
  url: capabilities/mailersend-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.mailersend.com/blog
- group: agent
  href: https://artifacts.apis.io/mailersend/agentic-access/mailersend-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailersend-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mailersend/security/mailersend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailersend-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mailersend/authentication/mailersend-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailersend-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mailersend
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mailersend
- group: company
  title: ''
  type: Website
  url: https://www.mailersend.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.mailersend.com/
- group: commercial
  href: https://artifacts.apis.io/mailersend/plans/mailersend-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailersend-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mailersend/rate-limits/mailersend-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mailersend-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mailersend/finops/mailersend-finops.yml
  title: ''
  type: FinOps
  url: finops/mailersend-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.mailersend.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.mailersend.com/api/v1/email
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.mailersend.com/sdk
- group: operate
  title: ''
  type: Support
  url: https://www.mailersend.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mailersend.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mailersend.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mailersend.com/
- group: build
  href: https://artifacts.apis.io/mailersend/packages/mailersend-packages.yml
  title: ''
  type: Packages
  url: packages/mailersend-packages.yml
- group: build
  href: https://artifacts.apis.io/mailersend/packages/mailersend-packages.yml
  title: ''
  type: SDKs
  url: packages/mailersend-packages.yml
- group: build
  href: https://artifacts.apis.io/mailersend/cli/mailersend-cli.yml
  title: ''
  type: CLI
  url: cli/mailersend-cli.yml
- group: agent
  href: https://artifacts.apis.io/mailersend/mcp/mailersend-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mailersend-mcp.yml
- group: build
  href: https://artifacts.apis.io/mailersend/mcp/mailersend-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/mailersend-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mailersend/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mailersend/llms/mailersend-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailersend-llms.txt
- group: agent
  href: https://artifacts.apis.io/mailersend/well-known/mailersend-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailersend-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mailersend/scopes/mailersend-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mailersend-scopes.yml
- group: design
  href: https://artifacts.apis.io/mailersend/conventions/mailersend-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailersend-conventions.yml
- group: design
  href: https://artifacts.apis.io/mailersend/errors/mailersend-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailersend-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailersend/errors/mailersend-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/mailersend-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mailersend/lifecycle/mailersend-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mailersend-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mailersend/conformance/mailersend-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailersend-conformance.yml
- group: design
  href: https://artifacts.apis.io/mailersend/data-model/mailersend-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailersend-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailersend/asyncapi/mailersend-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mailersend-webhooks.yml
- group: other
  href: https://artifacts.apis.io/mailersend/privacy/mailersend-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mailersend-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mailersend/mailersend-skills
created: '2026-05-08'
description: MailerSend is a transactional email and SMS platform built for developers. Its v1 REST API covers email sending (single, bulk to 500 objects per request, and scheduled up to 72 hours out), SMTP relay, templates, sending domains and DNS verification, sender identities, recipients and five suppression lists, inbound routing, activity and analytics, email verification, DMARC and blocklist monitoring, SMS, and account/token administration. Authentication is a domain-scoped bearer token drawn from a 30-value scope vocabulary. MailerSend ships six official SDKs, an official Laravel driver, a Go CLI with an interactive TUI, a remote OAuth-protected MCP server exposing 127 tools, and its own published Agent Skill — but no machine-readable API contract and no idempotency guarantee.
finops:
- has_sources: true
  method: derived
  name: MailerSend Finops
  primary_unit: account
  service_category: ''
  slug: mailersend-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mailersend.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mailersend.com over streamable HTTP requiring OAuth; 127 tools listed.
  name: MailerSend MCP Server
  slug: mailersend
modified: '2026-10-06'
name: MailerSend
nav: Providers
network: true
overview: 'MailerSend publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Bulk Email API, Domains API, Email API, and 5 more. Tagged areas include Email, Transactional Email, SMTP, Marketing, and Communications.


  The MailerSend catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  MailerSend''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, support, pricing, and 30 more developer resources.'
plans:
- name: MailerSend Plans Pricing
  plan_count: 9
  slug: mailersend-plans-pricing
- name: MailerSend Price Estimates
  plan_count: 0
  slug: mailersend-price-estimates
random_paper: 20
rate_limits:
- limit_count: 5
  name: MailerSend Rate Limits
  slug: mailersend-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: MailerSend API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: mailersend-rules
scopes:
- name: MailerSend Scopes
  scope_count: 30
  slug: mailersend-scopes
  summary_line: 30 scopes
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 20.4
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.32
  coverage:
    artifact_dirs: 38
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 55.8
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 59.5
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mailersend/mailersend-2026-06-20T184858.png
security:
- kind: authentication
  name: MailerSend Authentication
  slug: mailersend-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: MailerSend Domain Security
  slug: mailersend-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: MailerSend
  slug: mailersend
slug: mailersend
tags:
- Email
- Transactional Email
- SMTP
- Marketing
- Communications
- SMS
- Messaging
- Templates
- Webhook
- Email Verification
- Deliverability
- Analytics
- MCP
website: https://www.mailersend.com/
---
