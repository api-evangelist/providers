---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 7 published API entries'
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 56.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: AutoFi Agentic Access
  operation_count: 11
  slug: autofi-agentic-access
  summary_line: 11 operations · 8 acting
api_count: 1
apis:
- description: 'Live, OAuth-protected Model Context Protocol server served from the WordPress installation behind autofi.com, discovered through RFC 9728 protected-resource metadata. It is a site/content MCP surface '
  name: AutoFi MCP Server
  slug: autofi-mcp-server
- baseURL: https://api.autofi.com
  baseurl_source: declared
  description: To authorize requests to the AutoFi API you will need an `Access Token` (JWT). Requesting an `Access Token` requires authentication credentials which you can retrieve from the AutoFi admin panel (comi
  name: AutoFi Authorization API
  phrasing_intents:
  - id: postAuthToken
    intent: Request an access token
    question: How do I get a JWT to call the AutoFi API?
  phrasing_ops: 1
  slug: autofi-authorization-api
- baseURL: https://api.autofi.com
  baseurl_source: declared
  description: The Calculate Payment API from AutoFi — 3 operation(s) for calculate payment.
  name: AutoFi Calculate Payment API
  phrasing_intents:
  - id: postV1EstimateCash
    intent: Estimate a cash car payment
    question: How much would a cash purchase of this car cost?
  - id: postV1EstimateFinance
    intent: Estimate a financed car payment
    question: What would my monthly payment be on a financed car deal?
  - id: postV1EstimateLease
    intent: Estimate a leased car payment
    question: How much would a lease payment be for this car?
  phrasing_ops: 3
  slug: autofi-calculate-payment-api
- baseURL: https://api.autofi.com
  baseurl_source: declared
  description: A `dealer` is a required entity when requesting to create a loan application. If the dealer does not exist you need to first create the `dealer` to acquire the unique `dealer code` from AutoFi.
  name: AutoFi Dealers API
  phrasing_intents:
  - id: postV1DealerLookup
    intent: Find dealers by brand and OEM code
    question: Which AutoFi dealers sell a given brand?
  phrasing_ops: 1
  slug: autofi-dealers-api
- baseURL: https://api.autofi.com
  baseurl_source: declared
  description: The Dealmaker API from AutoFi — 2 operation(s) for dealmaker.
  name: AutoFi Dealmaker API
  phrasing_intents:
  - id: postV1Dealmaker
    intent: Start a new loan application
    question: How do I start a new loan application through Dealmaker?
  - id: postV1DealmakerCreditApplication
    intent: Start a credit application for a vehicle
    question: How do I start a credit application for a vehicle I already chose?
  phrasing_ops: 2
  slug: autofi-dealmaker-api
- baseURL: https://api.autofi.com
  baseurl_source: declared
  description: This section provides the methods available to submit and retrieve loan applications for your organization.
  name: AutoFi Loan Applications API
  phrasing_intents:
  - id: postV1LoanApplication
    intent: Apply for a car loan
    question: How do I submit a car loan application for a customer?
  - id: getV1LoanApplicationByLoanApplicationId
    intent: Get a loan application
    question: What are the details of a car loan application?
  - id: getV1LoanApplicationByLoanApplicationIdExternalResources
    intent: List external resources for a loan
    question: Which external systems hold data about a loan application?
  phrasing_ops: 3
  slug: autofi-loan-applications-api
- baseURL: https://api.autofi.com
  baseurl_source: declared
  description: The Prequalification API from AutoFi — 1 operation(s) for prequalification.
  name: AutoFi Prequalification API
  phrasing_intents:
  - id: postV1Prequalification
    intent: Get a prequalification for a car loan
    question: How much car loan can I qualify for before applying?
  phrasing_ops: 1
  slug: autofi-prequalification-api
artifact_total: 24
asyncapis:
- description: ''
  name: Autofi Webhooks
  slug: autofi-webhooks
collections:
- collection_type: open
  name: AutoFi API
  slug: open-autofi-api
common:
- group: agent
  href: https://artifacts.apis.io/autofi/agentic-access/autofi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autofi-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://autofi.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.autofi.com/api.html
- group: docs
  title: ''
  type: APIReference
  url: https://api.autofi.com/api.html
- group: company
  title: ''
  type: Blog
  url: https://www.autofi.com/news/
- group: operate
  title: ''
  type: Support
  url: https://www.autofi.com/support/
- group: start
  title: ''
  type: SignUp
  url: https://www.autofi.com/request-demo/
- group: start
  title: ''
  type: Login
  url: https://portal.autofi.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.autofi.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autofi.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AutoFi
- group: operate
  title: ''
  type: StatusPage
  url: https://status.autofi.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.autofi.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.autofi.com/
- group: auth
  title: ''
  type: Security
  url: https://trust.autofi.com/
- group: auth
  href: https://artifacts.apis.io/autofi/security/autofi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autofi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/autofi/security/autofi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/autofi-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/autofi/llms/autofi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autofi-llms.txt
- group: auth
  href: https://artifacts.apis.io/autofi/authentication/autofi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autofi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/autofi/scopes/autofi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/autofi-scopes.yml
- group: design
  href: https://artifacts.apis.io/autofi/conventions/autofi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autofi-conventions.yml
- group: design
  href: https://artifacts.apis.io/autofi/lifecycle/autofi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/autofi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/autofi/conformance/autofi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autofi-conformance.yml
- group: design
  href: https://artifacts.apis.io/autofi/errors/autofi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autofi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autofi/data-model/autofi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autofi-data-model.yml
- group: start
  href: https://artifacts.apis.io/autofi/sandbox/autofi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/autofi-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/autofi/rate-limits/autofi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autofi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/autofi/plans/autofi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autofi-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/autofi/packages/autofi-packages.yml
  title: ''
  type: Packages
  url: packages/autofi-packages.yml
- group: agent
  href: https://artifacts.apis.io/autofi/mcp/autofi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/autofi-mcp.yml
- group: build
  href: https://artifacts.apis.io/autofi/mcp/autofi-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/autofi-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/autofi/well-known/autofi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autofi-well-known.yml
- group: design
  href: https://artifacts.apis.io/autofi/asyncapi/autofi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/autofi-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/autofi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/autofi/overlays/autofi-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autofi-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/autofi/terms/autofi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/autofi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/autofi/privacy/autofi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autofi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/autofi/eligibility/autofi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/autofi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/autofi/data-license/autofi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/autofi-data-license.yml
created: '2026-07-17'
description: AutoFi ("The Sales Momentum Company") is an AI-powered automotive commerce platform that connects online and in-store car-buying experiences for dealerships, OEMs, lenders, and online marketplaces. Its products span digital retailing (online financing exploration and personalized deal paths with real payments and options), showroom solutions (in-store deal-structuring tools that preserve dealership profitability and buyer transparency), Dealmaker deal structuring, and Smartlink lead management. AutoFi publicly documents a REST API — the Lending-as-a-Service surface — at api.autofi.com covering JWT client credential authorization, loan application creation and retrieval, Dealmaker and credit application submission, dealer lookup, cash/finance/lease payment estimation, and prequalification, with a UAT sandbox that can simulate lender decisions. AutoFi was surfaced as a portfolio company of 500 Global.
finops:
- has_sources: true
  method: derived
  name: AutoFi Finops
  primary_unit: ''
  service_category: ''
  slug: autofi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/autofi.png
layout: provider
mcp_servers:
- description: AutoFi serves a live, OAuth-protected Model Context Protocol server from the WordPress installation that runs autofi.com. It was discovered through the RFC 9728 protected-resource metadata document at
  name: AutoFi MCP Server
  slug: autofi-mcp-oauth-server
modified: '2026-08-14'
name: AutoFi
nav: Providers
network: true
overview: 'AutoFi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authorization API, Calculate Payment API, Dealers API, and 4 more. Tagged areas include Company, Automotive, Fintech, Digital Retail, and Auto Finance.


  The AutoFi catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  AutoFi''s developer surface includes documentation, API reference, engineering blog, support, signup flow, authentication, sandbox, and 32 more developer resources.'
plans:
- name: AutoFi Plans Pricing
  plan_count: 0
  slug: autofi-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: AutoFi Rate Limits
  slug: autofi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: AutoFi API Rules
  rule_count: 55
  severity_counts:
    error: 45
    hint: 0
    info: 5
    warn: 5
  slug: autofi-rules
scopes:
- name: AutoFi Scopes
  scope_count: 7
  slug: autofi-scopes
  summary_line: 7 scopes
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 19.5
      score: 42.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.15
  coverage:
    artifact_dirs: 38
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 57.9
    developer_ergonomics: 47.8
    discoverability: 75.0
    operational_transparency: 54.8
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 42.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/autofi/autofi-2026-07-25T201824.png
security:
- kind: authentication
  name: AutoFi Authentication
  slug: autofi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AutoFi Domain Security
  slug: autofi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AutoFi Vulnerability Disclosure
  slug: autofi-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: AutoFi Trust Center
  slug: autofi-trust-center
  summary_line: SOC 2, SOC 3
skill_count: 4
skills:
- name: Authorize against the AutoFi API
  slug: autofi-authorize
  url: https://artifacts.apis.io/autofi/skills/autofi-authorize.md
- name: Estimate cash, finance and lease payments
  slug: autofi-estimate-payments
  url: https://artifacts.apis.io/autofi/skills/autofi-estimate-payments.md
- name: Submit a loan application and receive lender decisions
  slug: autofi-loan-application
  url: https://artifacts.apis.io/autofi/skills/autofi-loan-application.md
- name: Run a prequalification for a shopper
  slug: autofi-prequalification
  url: https://artifacts.apis.io/autofi/skills/autofi-prequalification.md
slug: autofi
tags:
- Company
- Automotive
- Fintech
- Digital Retail
- Auto Finance
- Dealership
- Sales Enablement
- Software-as-a-Service
- Lending
- Loan Origination
- Credit Decisioning
- Payment Calculation
- Prequalification
website: https://autofi.com
---
