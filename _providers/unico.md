---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    event_surface_described: verified
    idempotency: false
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
  score: 32.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.id.unico.app
  baseurl_source: declared
  description: The API contract (internally TCA / Check.Integration) — used when the integrator's own application owns the biometric capture and sends the image directly in the request. The verification result retur
  name: Unico IDCloud API
  slug: idcloud-api
- baseURL: https://api.idcloud.unico.app
  baseurl_source: declared
  description: The Web & SDK contract — used when Unico hosts the verification journey. The process is created before capture; the response carries a userRedirectUrl the end user is sent to by iFrame or redirect, pl
  name: Unico IDCloud Web & SDK API
  slug: idcloud-web-sdk
- baseURL: https://identity.acesso.io
  baseurl_source: declared
  description: 'The OAuth2 token service every IDCloud contract authenticates against. Implements the RFC 7523 JWT-bearer grant with an RS256-signed assertion exchanged for a one-hour access token, and serves a live '
  name: Unico Identity OAuth2
  slug: identity-oauth2
artifact_total: 15
asyncapis:
- description: ''
  name: Unico Webhooks
  slug: unico-webhooks
collections:
- collection_type: postman
  name: To Share
  slug: postman-unico-api-integration
- collection_type: postman
  name: unico - Authentication - Oauth2
  slug: postman-unico-oauth2
- collection_type: postman
  name: Plataforma Unico
  slug: postman-unico-web-sdk-integration
common:
- group: company
  title: ''
  type: Website
  url: https://www.unico.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.unico.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.unico.io/developers/api-reference/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.unico.io/developers/api-reference/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.unico.io/developers/api-reference/authentication
- group: operate
  title: ''
  type: Support
  url: https://www.unico.io/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://developer.unico.io/resources/faq
- group: company
  title: ''
  type: Blog
  url: https://www.unico.io/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unico-id
- group: operate
  title: ''
  type: StatusPage
  url: https://status.unico.io
- group: start
  title: ''
  type: Login
  url: https://business.unico.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://devcenter.unico.io/privacy/usa/policies/website-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://devcenter.unico.io/privacy/usa/policies/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://developer.unico.io/developers/api-reference/postman
- group: auth
  href: https://artifacts.apis.io/unico/security/unico-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/unico-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unico/security/unico-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unico-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unico/well-known/unico-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unico-security.txt
- group: auth
  href: https://artifacts.apis.io/unico/security/unico-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/unico-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/unico/security/unico-trust-center.yml
  title: ''
  type: Compliance
  url: security/unico-trust-center.yml
- group: design
  href: https://artifacts.apis.io/unico/conformance/unico-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unico-conformance.yml
- group: auth
  href: https://artifacts.apis.io/unico/authentication/unico-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unico-authentication.yml
- group: auth
  href: https://artifacts.apis.io/unico/scopes/unico-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/unico-scopes.yml
- group: operate
  href: https://artifacts.apis.io/unico/rate-limits/unico-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unico-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/unico/errors/unico-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unico-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unico/conventions/unico-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unico-conventions.yml
- group: design
  href: https://artifacts.apis.io/unico/lifecycle/unico-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unico-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/unico/changelog/unico-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unico-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/unico/plans/unico-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unico-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/unico/packages/unico-packages.yml
  title: ''
  type: Packages
  url: packages/unico-packages.yml
- group: build
  href: https://artifacts.apis.io/unico/packages/unico-packages.yml
  title: ''
  type: SDKs
  url: packages/unico-packages.yml
- group: design
  href: https://artifacts.apis.io/unico/components/unico-components.yml
  title: ''
  type: Components
  url: components/unico-components.yml
- group: start
  href: https://artifacts.apis.io/unico/sandbox/unico-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/unico-sandbox.yml
- group: design
  href: https://artifacts.apis.io/unico/data-model/unico-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unico-data-model.yml
- group: design
  href: https://artifacts.apis.io/unico/asyncapi/unico-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/unico-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/unico/mcp/unico-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/unico-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unico/llms/unico-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unico-llms.txt
- group: agent
  href: https://artifacts.apis.io/unico/well-known/unico-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unico-well-known.yml
- group: auth
  href: https://artifacts.apis.io/unico/security/unico-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unico-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/unico/terms/unico-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unico-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unico/privacy/unico-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unico-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unico/compliance/unico-compliance.yml
  title: ''
  type: Attestations
  url: compliance/unico-compliance.yml
created: '2026-09-02'
description: 'Unico (unico IDtech) is a Brazilian identity-technology company whose IDCloud platform performs facial-biometric identity verification, liveness detection, document capture and OCR, and fraud-risk decisioning for customer onboarding, step-up authentication and card-not-present payment verification. Founded out of Acesso Digital and headquartered in Sao Paulo with offices in Mexico City, Londrina and Menlo Park, it has raised roughly $338M across four rounds and states it processes 150M+ transactions per month on Google Cloud. Its public developer surface is two REST contracts — an API contract where the integrator owns the camera and sends the selfie in the request, and a Web & SDK contract where Unico hosts the whole verification journey — plus an outbound webhook, four native capture SDKs, and three published Postman collections. It publishes no OpenAPI: the developer portal''s own OpenAPI page reads "Placeholder OpenAPI specification."'
finops:
- has_sources: true
  method: derived
  name: Unico Finops
  primary_unit: ''
  service_category: ''
  slug: unico-finops
  template: true
image: https://developer.unico.io/img/unico-favicon.png
layout: provider
modified: '2026-09-02'
name: Unico
nav: Providers
network: true
overview: 'Unico is listed with 3 APIs on the [APIs.io](https://apis.io/) network: IDCloud API, IDCloud Web & SDK API, and Identity OAuth2. Tagged areas include Identity Verification, Biometrics, Facial Recognition, Liveness Detection, and KYC.


  The Unico catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Unico''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, changelog, and 34 more developer resources.'
plans:
- name: Unico Plans Pricing
  plan_count: 0
  slug: unico-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Unico Rate Limits
  slug: unico-rate-limits
scopes:
- name: Unico Scopes
  scope_count: 1
  slug: unico-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.96
      facet: regulatory
      mean: 17.9
      score: 44.3
      weight: 0.15
    base: 54.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.24
  coverage:
    artifact_dirs: 29
    catalog_earned: 48.0
    catalog_earned_first_party: 8.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 74.4
    discoverability: 78.6
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 58.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 44.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unico/unico-2026-10-11T131414.png
security:
- kind: authentication
  name: Unico Authentication
  slug: unico-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Unico Domain Security
  slug: unico-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Unico Vulnerability Disclosure
  slug: unico-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Unico Trust Center
  slug: unico-trust-center
  summary_line: SOC 2 Type 2, GDPR, ISO/IEC 42001, iBeta Level 1 (Presentation Attack Detection), iBeta Level 2 (Presentation Attack Detection), BixeLab Level 1 (Presentation Attack Detection), BixeLab Level 2 (Presentation Attack Detection), BixeLab Level 3 (Presentation Attack Detection), BixeLab Injection Attack Detection, Tested by NIST (face recognition)
slug: unico
tags:
- Identity Verification
- Biometrics
- Facial Recognition
- Liveness Detection
- KYC
- Fraud Prevention
- Onboarding
- Authentication
- AML
- Age Verification
- Document Verification
- Identity
- Brazil
- Latin America
website: https://www.unico.io
---
