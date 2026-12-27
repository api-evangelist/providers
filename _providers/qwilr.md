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
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for programmatically creating and managing Qwilr pages (proposals, quotes, contracts, reports) from templates and saved blocks, managing quote taxes, listing payment gateways and users, and s
  name: Qwilr API
  slug: qwilr-api
artifact_total: 11
asyncapis:
- description: ''
  name: Qwilr Webhooks
  slug: qwilr-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/qwilr/plans/qwilr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qwilr-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://qwilr.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.qwilr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.qwilr.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.qwilr.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.qwilr.com/docs/getting-started/quick-start
- group: operate
  title: ''
  type: Support
  url: https://help.qwilr.com/
- group: company
  title: ''
  type: Blog
  url: https://qwilr.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://qwilr.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.qwilr.com/#/signup
- group: start
  title: ''
  type: Login
  url: https://app.qwilr.com/#/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qwilr.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qwilr.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qwilr.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://product.qwilr.com/Qwilr-Product-Updates-2025-ZmP5Cml2THGA
- group: auth
  href: https://artifacts.apis.io/qwilr/authentication/qwilr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qwilr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qwilr/scopes/qwilr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/qwilr-scopes.yml
- group: agent
  href: https://artifacts.apis.io/qwilr/mcp/qwilr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qwilr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/qwilr/well-known/qwilr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qwilr-well-known.yml
- group: auth
  href: https://artifacts.apis.io/qwilr/well-known/qwilr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qwilr-security.txt
- group: auth
  href: https://artifacts.apis.io/qwilr/security/qwilr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qwilr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/qwilr/security/qwilr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/qwilr-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://qwilr.com/vulnerability-disclosure/
- group: auth
  href: https://artifacts.apis.io/qwilr/security/qwilr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qwilr-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.qwilr.com/
- group: design
  href: https://artifacts.apis.io/qwilr/conformance/qwilr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qwilr-conformance.yml
- group: design
  href: https://artifacts.apis.io/qwilr/lifecycle/qwilr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qwilr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/qwilr/conventions/qwilr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qwilr-conventions.yml
- group: design
  href: https://artifacts.apis.io/qwilr/data-model/qwilr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qwilr-data-model.yml
- group: design
  href: https://artifacts.apis.io/qwilr/asyncapi/qwilr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/qwilr-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/qwilr/llms/qwilr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qwilr-llms.txt
- group: commercial
  href: https://artifacts.apis.io/qwilr/terms/qwilr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qwilr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qwilr/privacy/qwilr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qwilr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qwilr/compliance/qwilr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/qwilr-compliance.yml
- group: other
  href: https://artifacts.apis.io/qwilr/eligibility/qwilr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qwilr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/qwilr/ai-preferences/qwilr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/qwilr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/qwilr/data-license/qwilr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qwilr-data-license.yml
created: '2026-07-17'
description: Qwilr is a document-experience platform for creating interactive, web-based sales proposals, quotes, contracts, and reports that replace static PDFs. Beyond the editor, Qwilr exposes a REST API (https://api.qwilr.com/v1) and a hosted, OAuth-protected Model Context Protocol (MCP) server that let teams generate branded pages from templates and reusable saved blocks, manage quote tax definitions and Qwilr Pay payment gateways, subscribe to page-lifecycle webhook events (viewed, accepted, set-live), and automate the sales workflow programmatically. API access is an Enterprise capability authenticated with bearer JWT access tokens. Qwilr is backed by Point Nine and maintains a public trust portal with SOC 2 Type 2, PCI DSS, and GDPR posture.
finops:
- has_sources: true
  method: derived
  name: Qwilr Finops
  primary_unit: user
  service_category: ''
  slug: qwilr-finops
  template: false
image: https://qwilr.com/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.qwilr.com over HTTP.
  name: Qwilr MCP Server
  slug: qwilr
modified: '2026-07-20'
name: Qwilr
nav: Providers
network: true
overview: 'Qwilr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Proposals, Documents, Sales, and Quotes.


  The Qwilr catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Qwilr''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Qwilr Plans Pricing
  plan_count: 4
  slug: qwilr-plans-pricing
- name: Qwilr Price Estimates
  plan_count: 0
  slug: qwilr-price-estimates
random_paper: 39
scopes:
- name: Qwilr Scopes
  scope_count: 1
  slug: qwilr-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    base: 55.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.03
  coverage:
    artifact_dirs: 27
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 94.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 45.2
  previous_composite: 60.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eidas
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qwilr/qwilr-2026-08-17T081434.png
security:
- kind: authentication
  name: Qwilr Authentication
  slug: qwilr-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Qwilr Domain Security
  slug: qwilr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Qwilr Vulnerability Disclosure
  slug: qwilr-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Qwilr Trust Center
  slug: qwilr-trust-center
  summary_line: SOC 2 Type 2, PCI DSS (Level 1, via Stripe), GDPR, UETA, eIDAS, E-SIGN Act
slug: qwilr
tags:
- Company
- Proposals
- Documents
- Sales
- Quotes
- Contracts
- E-Signature
- Webhook
- MCP
- Software-as-a-Service
website: https://qwilr.com
---
