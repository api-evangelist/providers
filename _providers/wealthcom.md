---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  band: agent-ready
  band_gated_from: agent-native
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
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Advisor API connects advisor applications to Wealth.com, exposing client, asset, document, contact, quiz, AI-notes, client-group and top-account resources over JSON HTTPS, with OAuth2 (authorizati
  name: Wealth.com Advisor API
  slug: wealthcom-advisor-api
artifact_total: 10
asyncapis:
- description: ''
  name: Wealthcom Webhooks
  slug: wealthcom-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/wealthcom/plans/wealthcom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wealthcom-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.wealth.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.wealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.wealth.com/advisor
- group: docs
  title: ''
  type: APIReference
  url: https://developer.wealth.com/advisor
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.wealth.com/advisor/authentication
- group: auth
  href: https://artifacts.apis.io/wealthcom/authentication/wealthcom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wealthcom-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wealthcom/scopes/wealthcom-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wealthcom-scopes.yml
- group: design
  href: https://artifacts.apis.io/wealthcom/asyncapi/wealthcom-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wealthcom-webhooks.yml
- group: design
  href: https://artifacts.apis.io/wealthcom/conventions/wealthcom-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wealthcom-conventions.yml
- group: operate
  href: https://artifacts.apis.io/wealthcom/rate-limits/wealthcom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wealthcom-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wealthcom/lifecycle/wealthcom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wealthcom-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wealth.com
- group: design
  href: https://artifacts.apis.io/wealthcom/errors/wealthcom-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wealthcom-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wealthcom/data-model/wealthcom-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wealthcom-data-model.yml
- group: design
  href: https://artifacts.apis.io/wealthcom/conformance/wealthcom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wealthcom-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.wealth.com/
- group: auth
  href: https://artifacts.apis.io/wealthcom/security/wealthcom-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wealthcom-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wealthcom/security/wealthcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wealthcom-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/wealthcom/well-known/wealthcom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wealthcom-well-known.yml
- group: agent
  href: https://artifacts.apis.io/wealthcom/llms/wealthcom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wealthcom-llms.txt
- group: build
  title: ''
  type: Integrations
  url: https://www.wealth.com/integrations/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wealth.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.wealth.com/login
- group: start
  title: ''
  type: Login
  url: https://app.wealth.com/login
- group: operate
  title: ''
  type: Support
  url: https://wealth.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.wealth.com/resources/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wealth.com/legal-policies/#tos-content
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wealth.com/legal-policies/#privacy-content
- group: other
  href: https://artifacts.apis.io/wealthcom/privacy/wealthcom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wealthcom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wealthcom/compliance/wealthcom-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wealthcom-compliance.yml
created: '2026-07-17'
description: Wealth.com is the industry-leading estate and tax planning platform for financial advisors, unifying estate document creation, tax intelligence, and its proprietary Ester AI assistant to help advisors deliver sophisticated planning at scale. For developers, Wealth.com publishes an Advisor API (OAuth2, JSON over HTTPS) that connects advisor applications to the platform for managing clients, assets, documents, contacts, quizzes, and AI notes, plus a webhook surface for real-time events and an Onboarding API for partner-referred client onboarding. A separate SFTP interface supports bulk data exchange. The company is backed by GV (Google Ventures) and integrates with Salesforce, Orion, Redtail, Wealthbox, Addepar, eMoney, and other advisor tools.
finops:
- has_sources: true
  method: derived
  name: Wealth.com Finops
  primary_unit: ''
  service_category: ''
  slug: wealthcom-finops
  template: true
image: https://www.wealth.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.wealth.com over HTTP.
  name: Wealth.com MCP Server
  slug: wealthcom
modified: '2026-07-21'
name: Wealth.com
nav: Providers
network: true
overview: 'Wealth.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Estate Planning, Tax Planning, and Wealth Management.


  The Wealth.com catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Wealth.com''s developer surface includes documentation, API reference, getting-started guide, authentication, pricing, signup flow, support, and 24 more developer resources.'
plans:
- name: Wealth.com Plans Pricing
  plan_count: 3
  slug: wealthcom-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Wealth.com Rate Limits
  slug: wealthcom-rate-limits
scopes:
- name: Wealth.com Scopes
  scope_count: 3
  slug: wealthcom-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    base: 48.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.21
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 51.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wealthcom/wealthcom-2026-08-17T082848.png
security:
- kind: authentication
  name: Wealth.com Authentication
  slug: wealthcom-authentication
  summary_line: oauth2/publicKey · 3 schemes
- kind: domain-security
  name: Wealth.com Domain Security
  slug: wealthcom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Wealth.com Trust Center
  slug: wealthcom-trust-center
  summary_line: SOC 2 Type 2
slug: wealthcom
tags:
- Company
- Enterprise
- Estate Planning
- Tax Planning
- Wealth Management
- Financial Advisors
- Fintech
- Artificial Intelligence
website: https://www.wealth.com
---
