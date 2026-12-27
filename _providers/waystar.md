---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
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
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Real-time and batch insurance eligibility and benefits verification, exchanging X12 270 inquiries and 271 responses to confirm coverage, plan details, copays, deductibles, and service-type benefits be
  name: Waystar Eligibility Verification API
  slug: waystar-eligibility-verification-api
- description: Automates prior authorization and referral determination and status, modeled on the X12 278 health care services review request/response. Covers submitting authorization requests, checking auth/referr
  name: Waystar Authorization & Referral API
  slug: waystar-prior-authorization-api
- description: Produces pre-service, good-faith patient cost estimates by combining eligibility/benefit data, contracted rates, and procedure codes to support price transparency and up-front patient collections. Mod
  name: Waystar Patient Estimation API
  slug: waystar-patient-estimation-api
- description: Submits, scrubs, edits, tracks, and manages professional, institutional, and dental claims through Waystar's clearinghouse, modeled on the X12 837P/837I/837D claim transaction set. Includes claim crea
  name: Waystar Claim Management API
  slug: waystar-claim-management-api
- description: Queries and monitors claim status across payers, modeled on the X12 276 status inquiry and 277 status response - returning received, accepted, pending, denied, and paid states. Supports both real-time
  name: Waystar Claim Status API
  slug: waystar-claim-status-api
- description: Retrieves electronic remittance advice (835/ERA), payments, and adjustments for automated payment posting and reconciliation, with raw X12 835 artifacts and parsed JSON. Modeled on the X12 835 transac
  name: Waystar Remittance & ERA API
  slug: waystar-remittance-era-api
- description: Identifies denied claims, exposes denial and remark codes and explanation-of-benefits detail, and supports appeal creation, packaging, and resubmission workflows. Modeled from Waystar's denial prevent
  name: Waystar Denial & Appeal Management API
  slug: waystar-denial-management-api
artifact_total: 13
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.waystar.com/clients-partners/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/waystar
- group: company
  title: ''
  type: Website
  url: https://www.waystar.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.waystar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.waystar.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.waystar.com/documents/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.waystar.com/documents/integration-basics/
- group: operate
  title: ''
  type: Support
  url: https://www.waystar.com/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WaystarInc
- group: start
  title: ''
  type: SignUp
  url: https://www.waystar.com/clients-partners/
- group: start
  title: ''
  type: Login
  url: https://www.waystar.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.waystar.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.waystar.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.waystar.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.waystar.com/feed/
- group: operate
  title: ''
  type: StatusPage
  url: http://status.esolutionsinc.com/
- group: auth
  title: ''
  type: Security
  url: https://www.waystar.com/responsible-disclosure/
- group: auth
  href: https://artifacts.apis.io/waystar/security/waystar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/waystar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/waystar/security/waystar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waystar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/waystar/authentication/waystar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/waystar-authentication.yml
- group: design
  href: https://artifacts.apis.io/waystar/conventions/waystar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/waystar-conventions.yml
- group: design
  href: https://artifacts.apis.io/waystar/conventions/waystar-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/waystar-conventions.yml
- group: design
  href: https://artifacts.apis.io/waystar/errors/waystar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/waystar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/waystar/lifecycle/waystar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/waystar-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/waystar/conformance/waystar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/waystar-conformance.yml
- group: start
  href: https://artifacts.apis.io/waystar/sandbox/waystar-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/waystar-sandbox.yml
- group: design
  href: https://artifacts.apis.io/waystar/data-model/waystar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/waystar-data-model.yml
- group: build
  href: https://artifacts.apis.io/waystar/packages/waystar-packages.yml
  title: ''
  type: Packages
  url: packages/waystar-packages.yml
- group: agent
  href: https://artifacts.apis.io/waystar/llms/waystar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/waystar-llms.txt
- group: commercial
  href: https://artifacts.apis.io/waystar/plans/waystar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/waystar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/waystar/rate-limits/waystar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/waystar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/waystar/finops/waystar-finops.yml
  title: ''
  type: FinOps
  url: finops/waystar-finops.yml
- group: commercial
  href: https://artifacts.apis.io/waystar/terms/waystar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/waystar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/waystar/privacy/waystar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/waystar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/waystar/eligibility/waystar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/waystar-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/waystar/data-license/waystar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/waystar-data-license.yml
created: '2026-07-04'
description: Waystar is a healthcare payments and revenue cycle management (RCM) software company that operates a national clearinghouse connecting providers to payers. Its cloud platform spans financial clearance (eligibility, prior authorization, patient estimation), claim management, payment and remittance management, and denial prevention and recovery. Waystar exposes integration through REST APIs, web services, HL7, sFTP/batch, RPA, and X12 EDI transactions (270/271 eligibility, 276/277 claim status, 837 claims, 835 remittance/ERA, 278 authorization). API access is delivered through a partner/developer program at developer.waystar.com; the portal renders its full documentation navigation to anyone but serves a login form in place of every document body, and sandbox accounts are provisioned by email rather than self-service. Waystar publishes no OpenAPI, no llms.txt, no MCP server, no agent card and no client SDK in any package registry. Authentication is six hand-rolled schemes rather
  than one - HMAC-SHA1 body signatures on the classic Developer Suite, HMAC-SHA256 Authorization headers on Patient Estimation, credentials in the POST body on the eligibility gateway, HTTP Basic, WS-Security UsernameToken inside CAQH CORE SOAP envelopes, and X.509 client certificates - with no OAuth 2.0 and no OpenID Connect anywhere. The API surface below is documented from Waystar's public product pages, its developer-portal structure and the underlying X12 standards rather than from a published machine-readable definition.
finops:
- has_sources: true
  method: derived
  name: Waystar Finops
  primary_unit: ''
  service_category: ''
  slug: waystar-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/waystar.png
layout: provider
modified: '2026-08-15'
name: Waystar
nav: Providers
network: true
overview: 'Waystar is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Revenue Cycle Management, Clearinghouse, Healthcare Payments, and Medical Billing.


  Waystar''s developer surface includes pricing, documentation, API reference, getting-started guide, support, signup flow, engineering blog, and 29 more developer resources.'
plans:
- name: Waystar Plans Pricing
  plan_count: 2
  slug: waystar-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 7
  name: Waystar Rate Limits
  slug: waystar-rate-limits
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 16.6
      score: 28.8
      weight: 0.15
    base: 41.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.45
  coverage:
    artifact_dirs: 29
    catalog_earned: 55.0
    catalog_earned_first_party: 20.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 62.5
    operational_transparency: 57.1
  previous_composite: 43.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: glba
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/waystar/waystar-2026-09-02T170509.png
security:
- kind: authentication
  name: Waystar Authentication
  slug: waystar-authentication
  summary_line: hmac-signature/http-basic/credentials-in-payload/ws-security-usernametoken/mutualTLS/saml2-sso · 9 schemes
- kind: domain-security
  name: Waystar Domain Security
  slug: waystar-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Waystar Vulnerability Disclosure
  slug: waystar-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: waystar
tags:
- Healthcare
- Revenue Cycle Management
- Clearinghouse
- Healthcare Payments
- Medical Billing
- X12 EDI
- Eligibility
- Claims
- Health Insurance
website: https://www.waystar.com/
---
