---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
api_count: 2
apis:
- description: RESTful API for the Mesh spend management platform. Documented capabilities include connectivity verification, virtual card lifecycle management (issuance, suspension, cancellation), merchant and cate
  name: Mesh Payments API
  slug: mesh-payments-api
- description: OAuth-protected Model Context Protocol (MCP) server operated by Mesh at api.meshpayments.com/mcp. The endpoint advertises RFC 9728 OAuth 2.0 Protected Resource Metadata at /.well-known/oauth-protected
  name: Mesh Payments MCP Server
  slug: mesh-payments-mcp-server
artifact_total: 11
asyncapis:
- description: ''
  name: Mesh Payments Webhooks
  slug: mesh-payments-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/mesh-payments/plans/mesh-payments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mesh-payments-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://meshpayments.com/feed/
- group: auth
  href: https://artifacts.apis.io/mesh-payments/security/mesh-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mesh-payments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meshpayments.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.meshpayments.com
- group: docs
  title: ''
  type: Documentation
  url: https://kb.meshpayments.com/support/integrators-corner/
- group: operate
  title: ''
  type: Support
  url: https://kb.meshpayments.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://kb.meshpayments.com/
- group: company
  title: ''
  type: Blog
  url: https://meshpayments.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mesh-payments
- group: commercial
  title: ''
  type: Pricing
  url: https://meshpayments.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.meshpayments.com/
- group: start
  title: ''
  type: Login
  url: https://app.meshpayments.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meshpayments.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meshpayments.com/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://meshpayments.com/feature-updates/
- group: operate
  href: https://artifacts.apis.io/mesh-payments/changelog/mesh-payments-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mesh-payments-changelog.yml
- group: build
  title: ''
  type: Integrations
  url: https://meshpayments.com/partners-and-integrations/
- group: agent
  href: https://artifacts.apis.io/mesh-payments/well-known/mesh-payments-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mesh-payments-well-known.yml
- group: agent
  href: https://artifacts.apis.io/mesh-payments/llms/mesh-payments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mesh-payments-llms.txt
- group: agent
  href: https://artifacts.apis.io/mesh-payments/mcp/mesh-payments-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mesh-payments-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mesh-payments/authentication/mesh-payments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mesh-payments-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mesh-payments/scopes/mesh-payments-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mesh-payments-scopes.yml
- group: design
  href: https://artifacts.apis.io/mesh-payments/conventions/mesh-payments-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mesh-payments-conventions.yml
- group: design
  href: https://artifacts.apis.io/mesh-payments/lifecycle/mesh-payments-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mesh-payments-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mesh-payments/conformance/mesh-payments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mesh-payments-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://meshpayments.com/security-is-our-priority/
- group: auth
  title: ''
  type: Security
  url: https://meshpayments.com/vulnerability-disclosure-policy/
- group: auth
  href: https://artifacts.apis.io/mesh-payments/security/mesh-payments-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mesh-payments-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mesh-payments/security/mesh-payments-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mesh-payments-trust-center.yml
- group: design
  href: https://artifacts.apis.io/mesh-payments/asyncapi/mesh-payments-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mesh-payments-webhooks.yml
- group: build
  href: https://artifacts.apis.io/mesh-payments/packages/mesh-payments-packages.yml
  title: ''
  type: Packages
  url: packages/mesh-payments-packages.yml
- group: commercial
  href: https://artifacts.apis.io/mesh-payments/terms/mesh-payments-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mesh-payments-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mesh-payments/privacy/mesh-payments-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mesh-payments-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mesh-payments/compliance/mesh-payments-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mesh-payments-compliance.yml
- group: other
  href: https://artifacts.apis.io/mesh-payments/eligibility/mesh-payments-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mesh-payments-eligibility.yml
created: '2026-08-04'
description: Mesh Payments is a global travel and expense (T&E) and spend management platform for finance teams, combining corporate virtual and physical card issuing, expense management, accounts payable, procurement (ProcurePay), travel booking and accounting automation in a single system. Mesh exposes a RESTful API on api.meshpayments.com for virtual card lifecycle management, merchant and category controls, metadata tagging, authorization and settlement retrieval and real-time balance queries, authenticated with either HMAC-SHA256 request signing or OAuth 2.0 client credentials. It also publishes an OAuth-protected Model Context Protocol (MCP) server at api.meshpayments.com/mcp and a configurable webhooks surface, plus ERP, HRIS and TMC integrations.
finops:
- has_sources: true
  method: derived
  name: Mesh Payments Finops
  primary_unit: ''
  service_category: ''
  slug: mesh-payments-finops
  template: true
image: https://meshpayments.com/wp-content/uploads/2026/05/meshpayments.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.meshpayments.com over HTTP.
  name: Mesh Payments MCP Server
  slug: mesh-payments
modified: '2026-10-06'
name: Mesh Payments
nav: Providers
network: true
overview: 'Mesh Payments is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Spend Management, Expense Management, and Corporate Cards.


  The Mesh Payments catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Mesh Payments'' developer surface includes documentation, support, engineering blog, pricing, signup flow, changelog, authentication, and 29 more developer resources.'
plans:
- name: Mesh Payments Plans Pricing
  plan_count: 0
  slug: mesh-payments-plans-pricing
random_paper: 35
scopes:
- name: Mesh Payments Scopes
  scope_count: 1
  slug: mesh-payments-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials/deviceCode
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.24
      facet: regulatory
      mean: 19.5
      score: 47.8
      weight: 0.15
    base: 43.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.6
  coverage:
    artifact_dirs: 26
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 47.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 47.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mesh-payments/mesh-payments-2026-08-07T172624.png
security:
- kind: authentication
  name: Mesh Payments Authentication
  slug: mesh-payments-authentication
  summary_line: http/oauth2/custom-hmac · 3 schemes
- kind: domain-security
  name: Mesh Payments Domain Security
  slug: mesh-payments-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Mesh Payments Vulnerability Disclosure
  slug: mesh-payments-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Mesh Payments Trust Center
  slug: mesh-payments-trust-center
  summary_line: SOC 1 Type II, SOC 2 Type II, PCI DSS, GDPR, CCPA, Vendor Security Alliance (VSA)
slug: mesh-payments
tags:
- Company
- Payments
- Spend Management
- Expense Management
- Corporate Cards
- Travel
- Accounts Payable
- Fintech
- Card Issuing
- Accounting Automation
website: https://meshpayments.com/
---
