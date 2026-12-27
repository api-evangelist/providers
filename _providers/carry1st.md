---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Carry1st Agentic Access
  operation_count: 6
  slug: carry1st-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api-gateway.carry1st.com
  baseurl_source: declared
  description: Obtain and refresh access tokens for Gateway API requests.
  name: Carry1st Authentication API
  slug: carry1st-authentication-api
- baseURL: https://api-gateway.carry1st.com
  baseurl_source: declared
  description: Discover the local payment methods available per country.
  name: Carry1st Payment Methods API
  slug: carry1st-payment-methods-api
- baseURL: https://api-gateway.carry1st.com
  baseurl_source: declared
  description: Create payment requests and query their status.
  name: Carry1st Payments API
  slug: carry1st-payments-api
- baseURL: https://api-gateway.carry1st.com
  baseurl_source: declared
  description: Request refunds against processed transactions.
  name: Carry1st Refunds API
  slug: carry1st-refunds-api
arazzos:
- description: Authenticate, create a signed payment request, and confirm the payment status.
  name: Pay1st - collect a payment
  slug: carry1st-collect-payment
artifact_total: 16
asyncapis:
- description: ''
  name: Carry1St Pay1St Webhooks
  slug: carry1st-pay1st-webhooks
collections:
- collection_type: open
  name: Pay1st Gateway Authentication API
  slug: open-carry1st-authentication-api
- collection_type: open
  name: Pay1st Gateway Authentication Payment Methods API
  slug: open-carry1st-payment-methods-api
- collection_type: open
  name: Pay1st Gateway Authentication Payments API
  slug: open-carry1st-payments-api
- collection_type: open
  name: Pay1st Gateway Authentication Refunds API
  slug: open-carry1st-refunds-api
common:
- group: other
  href: https://artifacts.apis.io/carry1st/overlays/carry1st-pay1st-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/carry1st-pay1st-gateway-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pay1st-docs.carry1st.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pay1st-docs.carry1st.com/
- group: docs
  title: ''
  type: APIReference
  url: https://pay1st-docs.carry1st.com/reference/gateway-api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://pay1st-docs.carry1st.com/reference/gateway-integration-step-by-step-checklist
- group: company
  title: ''
  type: Website
  url: https://www.carry1st.com/
- group: company
  title: ''
  type: Blog
  url: https://www.carry1st.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.carry1st.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.carry1st.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.carry1st.com/contact
- group: operate
  href: https://artifacts.apis.io/carry1st/changelog/carry1st-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/carry1st-changelog.yml
- group: auth
  href: https://artifacts.apis.io/carry1st/authentication/carry1st-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carry1st-authentication.yml
- group: design
  href: https://artifacts.apis.io/carry1st/conventions/carry1st-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/carry1st-conventions.yml
- group: design
  href: https://artifacts.apis.io/carry1st/conventions/carry1st-conventions.yml
  title: ''
  type: Conventions
  url: conventions/carry1st-conventions.yml
- group: design
  href: https://artifacts.apis.io/carry1st/errors/carry1st-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/carry1st-problem-types.yml
- group: start
  href: https://artifacts.apis.io/carry1st/sandbox/carry1st-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/carry1st-sandbox.yml
- group: design
  href: https://artifacts.apis.io/carry1st/lifecycle/carry1st-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/carry1st-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://pay1st-docs.carry1st.com/reference/gateway-migration-guide
- group: auth
  href: https://artifacts.apis.io/carry1st/security/carry1st-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carry1st-domain-security.yml
- group: design
  href: https://artifacts.apis.io/carry1st/conformance/carry1st-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carry1st-conformance.yml
- group: agent
  href: https://artifacts.apis.io/carry1st/well-known/carry1st-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/carry1st-well-known.yml
- group: agent
  href: https://artifacts.apis.io/carry1st/mcp/carry1st-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/carry1st-mcp.yml
- group: agent
  href: https://artifacts.apis.io/carry1st/llms/carry1st-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carry1st-llms.txt
- group: build
  href: https://artifacts.apis.io/carry1st/packages/carry1st-packages.yml
  title: ''
  type: Packages
  url: packages/carry1st-packages.yml
- group: design
  href: https://artifacts.apis.io/carry1st/data-model/carry1st-data-model.yml
  title: ''
  type: DataModel
  url: data-model/carry1st-data-model.yml
- group: design
  href: https://artifacts.apis.io/carry1st/asyncapi/carry1st-pay1st-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/carry1st-pay1st-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/carry1st/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/carry1st/agentic-access/carry1st-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/carry1st-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/carry1st/arazzo/carry1st-collect-payment.yml
  title: Pay1st - collect a payment
  type: Arazzo
  url: arazzo/carry1st-collect-payment.yml
- group: commercial
  href: https://artifacts.apis.io/carry1st/terms/carry1st-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carry1st-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carry1st/privacy/carry1st-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carry1st-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/carry1st/deprecation/carry1st-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/carry1st-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/carry1st/eligibility/carry1st-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carry1st-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/carry1st/data-license/carry1st-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carry1st-data-license.yml
created: '2026-07-17'
description: Carry1st is Africa's leading mobile games publisher and digital commerce platform, headquartered in South Africa and operating across high-growth African markets including Nigeria, South Africa, Kenya, Ghana, Egypt, and Morocco. Beyond publishing and distributing mobile games from partners such as Riot Games, Activision, and Supercell, Carry1st operates Pay1st, a payment gateway that lets digital-content and game developers accept payments through 120+ local payment methods across six African geographies. Pay1st offers a single unified API, acts as Merchant of Record (handling compliance, taxation, FX, and risk so businesses collect in USD), and supports hosted-payment, game-client, and Carry1st Shop marketplace integration styles. Carry1st is backed by a16z. This profile was enriched by the API Evangelist pipeline from the public Pay1st developer documentation.
image: https://www.carry1st.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Carry1st
nav: Providers
network: true
overview: 'Carry1st publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Payment Methods API, Payments API, and 1 more. Tagged areas include Company, Payments, Payment Gateway, Fintech, and Gaming.


  The Carry1st catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Carry1st''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, authentication, and 27 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Carry1st API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: carry1st-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.07
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 23.4
    developer_ergonomics: 51.7
    discoverability: 73.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/carry1st/carry1st-2026-07-25T204645.png
security:
- kind: authentication
  name: Carry1st Authentication
  slug: carry1st-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Carry1st Domain Security
  slug: carry1st-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Collect a payment with Pay1st
  slug: carry1st-collect-payment
  url: https://artifacts.apis.io/carry1st/skills/carry1st-collect-payment.md
- name: Refund a Pay1st transaction
  slug: carry1st-refund-payment
  url: https://artifacts.apis.io/carry1st/skills/carry1st-refund-payment.md
slug: carry1st
tags:
- Company
- Payments
- Payment Gateway
- Fintech
- Gaming
- Mobile Games
- Africa
- Digital Commerce
- Merchant of Record
- Games Publishing
website: https://www.carry1st.com/
---
