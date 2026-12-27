---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Customer API is for Jiko customers integrating Jiko directly into their own internal systems. It uses OAuth 2.0 (authorization code and client credentials flows) with Private Key JWT client authen
  name: Jiko Customer API
  slug: jiko-customer-api
- description: The Partner API is for applications that embed Jiko's services and offer Jiko products to their own customers. It authenticates with a bearer token obtained via Login, and requires an x-jiko-idempoten
  name: Jiko Partner API
  slug: jiko-partner-api
artifact_total: 10
asyncapis:
- description: ''
  name: Jiko Webhooks
  slug: jiko-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://jiko.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.jiko.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jiko.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.jiko.io/products/customer-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.jiko.io/products/customer-api/guides/oauth/getting-started
- group: company
  title: ''
  type: Blog
  url: https://jiko.com/blog
- group: operate
  title: ''
  type: Support
  url: https://jiko.com
- group: start
  title: ''
  type: SignUp
  url: https://authentication-portal.sandbox-api.jikoservices.com/sign-up
- group: start
  title: ''
  type: Portal
  url: https://business.jiko.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jiko.com/agreements-disclosures
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jiko.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://jiko.com/trust-and-safety
- group: auth
  title: ''
  type: Compliance
  url: https://jiko.com/trust-and-safety
- group: auth
  href: https://artifacts.apis.io/jiko/authentication/jiko-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jiko-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jiko/scopes/jiko-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/jiko-scopes.yml
- group: design
  href: https://artifacts.apis.io/jiko/conventions/jiko-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jiko-conventions.yml
- group: design
  href: https://artifacts.apis.io/jiko/conventions/jiko-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/jiko-conventions.yml
- group: operate
  href: https://artifacts.apis.io/jiko/rate-limits/jiko-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jiko-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/jiko/changelog/jiko-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jiko-changelog.yml
- group: start
  href: https://artifacts.apis.io/jiko/sandbox/jiko-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/jiko-sandbox.yml
- group: design
  href: https://artifacts.apis.io/jiko/lifecycle/jiko-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jiko-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jiko/asyncapi/jiko-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/jiko-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/jiko/well-known/jiko-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jiko-well-known.yml
- group: agent
  href: https://artifacts.apis.io/jiko/mcp/jiko-mcp.yml
  title: Jiko MCP Server (candidate)
  type: X-MCPServerCandidate
  url: mcp/jiko-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jiko/llms/jiko-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jiko-llms.txt
- group: design
  href: https://artifacts.apis.io/jiko/conformance/jiko-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jiko-conformance.yml
- group: auth
  href: https://artifacts.apis.io/jiko/security/jiko-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jiko-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jiko/security/jiko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jiko-domain-security.yml
- group: design
  href: https://artifacts.apis.io/jiko/data-model/jiko-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jiko-data-model.yml
- group: agent
  href: https://artifacts.apis.io/jiko/skills/_index.yml
  title: Jiko Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/jiko/privacy/jiko-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jiko-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jiko/compliance/jiko-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jiko-compliance.yml
- group: other
  href: https://artifacts.apis.io/jiko/eligibility/jiko-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jiko-eligibility.yml
created: '2026-07-17'
description: Jiko is a fintech infrastructure company that turns idle cash into US Treasury bills held in the customer's own name, combining a nationally chartered bank, a registered broker-dealer, and a real-time settlement network (JikoNet) behind a single API. Its "Jiko as a Service" platform lets partners embed T-bill-backed accounts, virtual and physical debit cards, pockets (paired bank + brokerage accounts), and multi-rail money movement (ACH, wire, SWIFT, cards, and 24/7 on-us JikoNet transfers) into their own applications. Jiko exposes two OAuth 2.0 / HMAC-secured REST APIs — a Customer API for direct integrators and a Partner API for embedding Jiko products on behalf of end customers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jiko.png
layout: provider
modified: '2026-07-19'
name: Jiko
nav: Providers
network: true
overview: 'Jiko is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Payments, Treasury, and Embedded Finance.


  The Jiko catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Jiko''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, developer portal, and 26 more developer resources.'
random_paper: 29
rate_limits:
- limit_count: 16
  name: Jiko Rate Limits
  slug: jiko-rate-limits
scopes:
- name: Jiko Scopes
  scope_count: 25
  slug: jiko-scopes
  summary_line: 25 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.55
      facet: regulatory
      mean: 19.5
      score: 29.8
      weight: 0.15
    base: 48.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.42
  coverage:
    artifact_dirs: 23
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 50.4
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jiko/jiko-2026-08-17T123926.png
security:
- kind: authentication
  name: Jiko Authentication
  slug: jiko-authentication
  summary_line: oauth2/openIdConnect/http · 2 schemes
- kind: domain-security
  name: Jiko Domain Security
  slug: jiko-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Jiko Trust Center
  slug: jiko-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 2
skills:
- name: Authenticate to the Jiko Partner API and monitor customer cards
  slug: jiko-partner-monitor-cards
  url: https://artifacts.apis.io/jiko/skills/jiko-partner-monitor-cards.md
- name: Subscribe to Jiko transfer events and reconcile
  slug: jiko-subscribe-to-transfer-events
  url: https://artifacts.apis.io/jiko/skills/jiko-subscribe-to-transfer-events.md
slug: jiko
tags:
- Company
- Banking
- Payments
- Treasury
- Embedded Finance
- Fintech
- Cards
- Settlement
- Broker-Dealer
- Banking as a Service
website: https://jiko.com
---
