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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote MCP server (JSON-RPC 2.0 over streamable HTTP, stateless) exposing 223 documented tools for threads, outbound SMS/email, contacts, identities, labels, search, drafts, notes, AI features, agents
  name: CommSync MCP Server
  slug: commsync-ai-mcp-server
- description: Outbound webhooks for 12 events (message.received, message.sent, message.status_changed, thread.created, email.opened, attachment.extracted, message.entities_extracted, contact.merged, email_account.h
  name: CommSync Webhooks
  slug: commsync-ai-webhooks
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/commsync-ai/rate-limits/commsync-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/commsync-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/commsync-ai/plans/commsync-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/commsync-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/commsync-ai/conventions/commsync-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/commsync-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/commsync-ai/conventions/commsync-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/commsync-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://commsync.ai/security
- group: auth
  href: https://artifacts.apis.io/commsync-ai/authentication/commsync-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/commsync-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/commsync-ai/scopes/commsync-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/commsync-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/commsync-ai/lifecycle/commsync-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/commsync-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/commsync-ai/lifecycle/commsync-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/commsync-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/commsync-ai/errors/commsync-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/commsync-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/commsync-ai/conformance/commsync-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/commsync-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/commsync-ai/llms/commsync-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/commsync-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/commsync-ai/mcp/commsync-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/commsync-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/commsync-ai/well-known/commsync-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/commsync-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/commsync-ai/well-known/commsync-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/commsync-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/commsync-ai/hosts/commsync-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commsync-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/commsync-ai/integrations/commsync-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/commsync-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/commsync-ai/vendors/commsync-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commsync-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/commsync-ai/security/commsync-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/commsync-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/commsync-ai/security/commsync-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/commsync-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/commsync-ai/security/commsync-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commsync-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://commsync.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://commsync.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://commsync.ai/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://commsync.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://commsync.ai/login?mode=signup
- group: start
  title: ''
  type: Login
  url: https://commsync.ai/login
- group: operate
  title: ''
  type: Support
  url: https://commsync.ai/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.commsync.ai/
- group: auth
  title: ''
  type: Security
  url: https://commsync.ai/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://commsync.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://commsync.ai/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://commsync.ai/llms.txt
- group: commercial
  href: https://artifacts.apis.io/commsync-ai/terms/commsync-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/commsync-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/commsync-ai/privacy/commsync-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/commsync-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/commsync-ai/eligibility/commsync-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/commsync-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/commsync-ai/ai-preferences/commsync-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/commsync-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/commsync-ai/data-license/commsync-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/commsync-ai-data-license.yml
created: '2026-11-04'
description: CommSync is an AI-native unified inbox for SMS and email, operated by Haven Media Solutions LLC (commsync.ai). It merges every text, email, call and voicemail from a contact into one threaded conversation, connecting phone providers (Quo, JustCall, Twilio, Skyetel, RingCentral, Telnyx, Aircall) and mailboxes (Gmail, Outlook, IMAP). An AI layer adds inbox triage, a twice-daily Daily Brief, agentic search ('Ask') over years of history and autonomous reply agents, and the platform is exposed to external tools through a remote MCP server, webhooks, API keys and an n8n integration.
image: https://commsync.ai/og/home.png
layout: provider
mcp_servers:
- description: Unified SMS + email inbox. Read threads, send and schedule messages, keep drafts, notes, and to-dos, comment with teammates, build, test, and supervise AI agents, manage contacts and labels, configure
  name: CommSync
  slug: commsync
modified: '2026-11-04'
name: CommSync
nav: Providers
network: true
overview: 'CommSync is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Unified Inbox, SMS, Email, and Messaging.


  CommSync''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, support, and 32 more developer resources.'
plans:
- name: CommSync Plans Pricing
  plan_count: 3
  slug: commsync-ai-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: CommSync Rate Limits
  slug: commsync-ai-rate-limits
scopes:
- name: CommSync Scopes
  scope_count: 1
  slug: commsync-ai-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.36
      facet: regulatory
      mean: 20.4
      score: 36.1
      weight: 0.15
    base: 42.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.86
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 85.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CommSync Authentication
  slug: commsync-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CommSync Domain Security
  slug: commsync-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CommSync Vulnerability Disclosure
  slug: commsync-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: CommSync Trust Center
  slug: commsync-ai-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: commsync-ai
tags:
- Company
- Unified Inbox
- SMS
- Email
- Messaging
- Artificial Intelligence
- AI Agents
- MCP
- Webhook
- Communications
website: https://commsync.ai/
---
