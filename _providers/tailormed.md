---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: REST API for exchanging patient, prescription, encounter and assistance-program application data between a health system, clinic or pharmacy and the TailorMed platform. Part of TailorMed's DTA (Data T
  name: TailorMed Application Data API
  slug: tailormed-application-data-api
- description: REST API for submitting and reconciling claims data against TailorMed's affordability and assistance workflows. Versioned v1.1. Reference published only on the customer-only TailorMed Implementation H
  name: TailorMed Claims Data API
  slug: tailormed-claims-data-api
- description: TailorMed's HL7 and FHIR integration program for keeping patient, prescription and program data in sync with the EHR, including an Epic MyChart integration. Its own version line, currently v1.5.3, wit
  name: TailorMed HL7 & FHIR Data Exchange
  slug: tailormed-hl7-fhir-data-exchange
- description: OpenID Connect / OAuth 2.0 authorization server for the TailorMed platform, served from TailorMed's own domain (an Okta org authorization server on the custom domain auth.tailormed.com, issuer https:/
  name: TailorMed Platform Identity
  slug: tailormed-platform-identity
artifact_total: 11
asyncapis:
- description: ''
  name: Tailormed Webhooks
  slug: tailormed-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/tailormed/security/tailormed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tailormed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tailormed.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hub.tailormed.co/
- group: docs
  title: ''
  type: Documentation
  url: https://hub.tailormed.co/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://hub.tailormed.co/dta/api-documentation
- group: start
  title: ''
  type: Login
  url: https://hub.tailormed.co/login
- group: company
  title: ''
  type: Blog
  url: https://www.tailormed.com/news-blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tailormed.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tailormed.com/legal/privacy-notice
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tailormed---medical-journey-innovations/
- group: agent
  href: https://artifacts.apis.io/tailormed/well-known/tailormed-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tailormed-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tailormed/authentication/tailormed-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tailormed-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tailormed/scopes/tailormed-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tailormed-scopes.yml
- group: design
  href: https://artifacts.apis.io/tailormed/conformance/tailormed-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tailormed-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tailormed/conformance/tailormed-conformance.yml
  title: ''
  type: Compliance
  url: conformance/tailormed-conformance.yml
- group: design
  href: https://artifacts.apis.io/tailormed/lifecycle/tailormed-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tailormed-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tailormed/changelog/tailormed-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tailormed-changelog.yml
- group: design
  href: https://artifacts.apis.io/tailormed/conventions/tailormed-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tailormed-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/tailormed/plans/tailormed-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tailormed-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tailormed/rate-limits/tailormed-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tailormed-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/tailormed/asyncapi/tailormed-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tailormed-webhooks.yml
- group: build
  href: https://artifacts.apis.io/tailormed/packages/tailormed-packages.yml
  title: ''
  type: Packages
  url: packages/tailormed-packages.yml
- group: agent
  href: https://artifacts.apis.io/tailormed/llms/tailormed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tailormed-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tailormed/terms/tailormed-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tailormed-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tailormed/privacy/tailormed-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tailormed-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tailormed/eligibility/tailormed-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tailormed-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tailormed/ai-preferences/tailormed-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tailormed-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tailormed/data-license/tailormed-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tailormed-data-license.yml
created: '2026-08-29'
description: TailorMed is a medication success platform that removes access, affordability and adherence barriers across the patient medication journey. Its software connects patients, health systems, clinics, pharmacies and life sciences companies to financial assistance, copay, foundation and free-drug programs, and keeps patient, prescription and program data in sync with the record of care via HL7/FHIR, a REST API, or SFTP file exchange. The product line spans TailorMed Core, Connect, Complete, Amplify and Alliance. TailorMed runs a versioned integration program — an Application Data API, a Claims Data API, a webhook guide and an HL7/FHIR data exchange — documented on a customer-only Implementation Hub; no machine-readable contract is published publicly.
finops:
- has_sources: true
  method: derived
  name: TailorMed Finops
  primary_unit: ''
  service_category: ''
  slug: tailormed-finops
  template: true
image: https://cdn.prod.website-files.com/698cbb7585b4223e82472527/69e8fb0b9cc55b51bd526799_TailorMed-Share.png
layout: provider
modified: '2026-08-29'
name: TailorMed
nav: Providers
network: true
overview: 'TailorMed is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health IT, Medication Access, and Medication Affordability.


  The TailorMed catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  TailorMed''s developer surface includes documentation, API reference, engineering blog, authentication, changelog, and 23 more developer resources.'
plans:
- name: TailorMed Plans Pricing
  plan_count: 0
  slug: tailormed-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: TailorMed Rate Limits
  slug: tailormed-rate-limits
scopes:
- name: TailorMed Scopes
  scope_count: 8
  slug: tailormed-scopes
  summary_line: 8 scopes
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 12.1
      score: 33.1
      weight: 0.15
    base: 38.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.8
  coverage:
    artifact_dirs: 26
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 39.5
    discoverability: 62.5
    operational_transparency: 21.4
  previous_composite: 41.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitech
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tailormed/tailormed-2026-09-02T162452.png
security:
- kind: authentication
  name: TailorMed Authentication
  slug: tailormed-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TailorMed Domain Security
  slug: tailormed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tailormed
tags:
- Company
- Healthcare
- Health IT
- Medication Access
- Medication Affordability
- Financial Navigation
- Patient Assistance
- Pharmacy
- Oncology
- Revenue Cycle
- HL7
- FHIR
- Life Sciences
website: https://www.tailormed.com
---
