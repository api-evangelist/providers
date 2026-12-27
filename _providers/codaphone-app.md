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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for sending and receiving business texts, managing numbers, contacts, lists, campaigns and webhooks, as documented in the CodaPhone API reference.
  name: CodaPhone API
  slug: codaphone-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/codaphone-app/rate-limits/codaphone-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/codaphone-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/codaphone-app/plans/codaphone-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codaphone-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/codaphone-app/conventions/codaphone-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/codaphone-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/codaphone-app/conventions/codaphone-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codaphone-app-conventions.yml
- group: start
  href: https://artifacts.apis.io/codaphone-app/sandbox/codaphone-app-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/codaphone-app-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/codaphone-app/authentication/codaphone-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codaphone-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/codaphone-app/lifecycle/codaphone-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codaphone-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/codaphone-app/errors/codaphone-app-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/codaphone-app-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/codaphone-app/llms/codaphone-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codaphone-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/codaphone-app/mcp/codaphone-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codaphone-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/codaphone-app/hosts/codaphone-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codaphone-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/codaphone-app/integrations/codaphone-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/codaphone-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/codaphone-app/vendors/codaphone-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codaphone-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/codaphone-app/security/codaphone-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codaphone-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codaphone.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://codaphone.app/developers
- group: docs
  title: ''
  type: Documentation
  url: https://codaphone.app/guides
- group: docs
  title: ''
  type: APIReference
  url: https://codaphone.app/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://codaphone.app/docs/quickstart/curl
- group: commercial
  title: ''
  type: Pricing
  url: https://codaphone.app/pricing
- group: start
  title: ''
  type: SignUp
  url: https://codaphone.app/app/signup
- group: start
  title: ''
  type: Login
  url: https://codaphone.app/app/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codaphone.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codaphone.app/privacy
- group: build
  title: ''
  type: Integrations
  url: https://codaphone.app/integrations
- group: agent
  title: ''
  type: LLMsTxt
  url: https://codaphone.app/llms.txt
- group: operate
  title: ''
  type: Support
  url: mailto:support@codaphone.app
- group: commercial
  href: https://artifacts.apis.io/codaphone-app/terms/codaphone-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codaphone-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codaphone-app/privacy/codaphone-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codaphone-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codaphone-app/eligibility/codaphone-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codaphone-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/codaphone-app/ai-preferences/codaphone-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/codaphone-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/codaphone-app/data-license/codaphone-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codaphone-app-data-license.yml
created: '2026-11-04'
description: 'CodaPhone (operated by CodaSMS Technologies) is a two-way business texting platform: a business gets its own dedicated number, a shared team inbox for customer conversations, and bulk SMS campaigns with built-in 10DLC registration, TCPA-aligned consent records and automatic STOP/opt-out handling. It targets home and field services, real estate, salons and clinics, and local shops, and exposes a REST API (api.codaphone.app), webhooks and a hosted MCP server (mcp.codaphone.app) on every plan, plus Zapier, Slack and HubSpot integrations. The site describes the product as pre-launch, US numbers first.'
image: https://codaphone.app/brand/og-image.png
layout: provider
mcp_servers:
- description: Hosted (remote) MCP server for the CodaPhone business texting platform. Exposes 14 tools to check the account, search and provision a number, send messages and check delivery status, read and mark con
  name: CodaPhone MCP Server
  slug: codaphone-mcp-server
modified: '2026-11-04'
name: CodaPhone
nav: Providers
network: true
overview: 'CodaPhone is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SMS, Business Texting, Messaging, and Shared Inbox.


  CodaPhone''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 25 more developer resources.'
plans:
- name: CodaPhone Plans Pricing
  plan_count: 6
  slug: codaphone-app-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 3
  name: CodaPhone Rate Limits
  slug: codaphone-app-rate-limits
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.24
      facet: regulatory
      mean: 20.4
      score: 12.1
      weight: 0.15
    base: 38.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.39
  coverage:
    artifact_dirs: 22
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CodaPhone Authentication
  slug: codaphone-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CodaPhone Domain Security
  slug: codaphone-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: codaphone-app
tags:
- Company
- SMS
- Business Texting
- Messaging
- Shared Inbox
- SMS Campaigns
- 10DLC
- Webhook
- MCP
website: https://codaphone.app/
---
