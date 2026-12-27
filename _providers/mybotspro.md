---
access_model:
  confidence: high
  label: Self-service SaaS, no public API
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://mybots.pro/#pricing
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
  score: 26.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'The myBots identity provider, running OpenIddict. This is the only surface in the estate that publishes a complete, anonymous, machine-readable contract: RFC 8414 authorization-server metadata and an '
  name: myBots Identity (OAuth 2.0 / OpenID Connect)
  slug: mybots-identity-oauth-20-openid-connect
- description: 'The anonymous configuration API behind the embeddable Mia AI web-chat widget. A single published operation, GET /api/IntegrationApp/public/webchat/{channel}/config, returns the launcher accent color, '
  name: myBots Web Chat Public API
  slug: mybots-web-chat-public-api
- description: 'The bearer-gated REST API the Mia AI application calls to operate a tenant''s agents, subscription and channels. Confirmed live — /api/Subscribe/program answers HTTP 401 with www-authenticate: Bearer, '
  name: myBots Tenant API
  slug: mybots-tenant-api
artifact_total: 9
common:
- group: company
  title: ''
  type: Blog
  url: https://mybots.pro/blog/
- group: company
  title: ''
  type: Website
  url: https://mybots.pro
- group: operate
  title: ''
  type: Support
  url: mailto:service@mybots.pro
- group: commercial
  title: ''
  type: Pricing
  url: https://mybots.pro/#pricing
- group: start
  title: ''
  type: Login
  url: https://mia.mybots.pro/auth/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mybots.pro/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mybots.pro/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/mybotsjp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mybots-pro
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/mybots.pro
- group: other
  title: ''
  type: Telegram
  url: https://t.me/mybots_probot
- group: auth
  href: https://artifacts.apis.io/mybotspro/security/mybotspro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mybotspro-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mybotspro/well-known/mybotspro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mybotspro-well-known.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://auth.mybots.pro/.well-known/openid-configuration
- group: auth
  href: https://artifacts.apis.io/mybotspro/authentication/mybotspro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mybotspro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mybotspro/scopes/mybotspro-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mybotspro-scopes.yml
- group: design
  href: https://artifacts.apis.io/mybotspro/conformance/mybotspro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mybotspro-conformance.yml
- group: design
  href: https://artifacts.apis.io/mybotspro/conventions/mybotspro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mybotspro-conventions.yml
- group: design
  href: https://artifacts.apis.io/mybotspro/errors/mybotspro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mybotspro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mybotspro/lifecycle/mybotspro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mybotspro-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/mybotspro/plans/mybotspro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mybotspro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mybotspro/rate-limits/mybotspro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mybotspro-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/mybotspro/components/mybotspro-components.yml
  title: ''
  type: Components
  url: components/mybotspro-components.yml
- group: build
  href: https://artifacts.apis.io/mybotspro/packages/mybotspro-packages.yml
  title: ''
  type: Packages
  url: packages/mybotspro-packages.yml
- group: agent
  href: https://artifacts.apis.io/mybotspro/llms/mybotspro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mybotspro-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mybotspro/terms/mybotspro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mybotspro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mybotspro/privacy/mybotspro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mybotspro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mybotspro/eligibility/mybotspro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mybotspro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mybotspro/ai-preferences/mybotspro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mybotspro-ai-preferences.yml
created: '2026-07-17'
description: 'myBots (operated by Global AI Group, Inc.) builds enterprise AI sales and support agents for messaging channels — WhatsApp, Instagram, Telegram, LinkedIn and web chat, under the Mia AI product name. Each agent qualifies inbound leads, answers questions from the business''s own knowledge base in its brand voice, books appointments on a connected calendar, recommends products from a live catalog, and syncs contacts and deals to HubSpot, Bitrix, Pipedrive, amoCRM or Google Sheets. It is a no-developer SaaS aimed at business teams, priced per message rather than per seat. myBots publishes no developer portal, no API reference and no machine-readable API specification of any kind — no OpenAPI, AsyncAPI, GraphQL SDL, Postman collection, MCP server or A2A agent card exists on any of its hosts. It does run real, reachable API infrastructure behind the product: a live OAuth 2.0 / OpenID Connect authorization server at auth.mybots.pro that serves complete anonymous discovery metadata,
  a bearer-gated tenant API at client.mybots.pro, and one anonymous public operation at notification.mybots.pro that configures the embeddable web-chat widget. Surfaced as a portfolio company of 500 Global and added to the API Evangelist network.'
image: https://mybots.pro/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mybots.pro over HTTP.
  name: Mybots.pro MCP Server
  slug: mybotspro
modified: '2026-10-06'
name: Mybots.pro
nav: Providers
network: true
overview: 'Mybots.pro is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Conversational AI, Messaging, and Chatbots.


  Mybots.pro''s developer surface includes engineering blog, support, pricing, authentication, and 25 more developer resources.'
plans:
- name: Mybots.pro Plans Pricing
  plan_count: 5
  slug: mybotspro-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Mybots.pro Rate Limits
  slug: mybotspro-rate-limits
scopes:
- name: Mybots.pro Scopes
  scope_count: 6
  slug: mybotspro-scopes
  summary_line: 6 scopes · authorizationCode/clientCredentials/password
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 17.9
      score: 28.0
      weight: 0.15
    base: 26.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.95
  coverage:
    artifact_dirs: 22
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.3
    operational_transparency: 0.0
  previous_composite: 27.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mybotspro/mybotspro-2026-08-07T184510.png
security:
- kind: authentication
  name: Mybots.pro Authentication
  slug: mybotspro-authentication
  summary_line: oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Mybots.pro Domain Security
  slug: mybotspro-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mybotspro
tags:
- Company
- AI Agents
- Conversational AI
- Messaging
- Chatbots
- Customer Service
- Sales Automation
- WhatsApp
- Telegram
- Instagram
- Omnichannel
- Lead Qualification
website: https://mybots.pro
---
