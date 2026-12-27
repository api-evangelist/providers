---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://eligible.com/pricing
  - https://eligible.com/signup
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
  score: 24.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: The Coverage API performs real-time insurance eligibility and benefits verification for a patient against a payer. Clients submit provider NPI, payer ID, and member identity information and receive st
  name: Eligible Coverage API
  slug: coverage
- description: The Claims API supports submission, tracking, and status checking of professional and institutional healthcare claims to payers across the Eligible network. The API also provides claim acknowledgement
  name: Eligible Claims API
  slug: claims
- description: The Payment Estimation API calculates expected patient out-of-pocket amounts for a service before it is rendered, combining benefit details from a coverage check with provider contracted rates and acc
  name: Eligible Payment Estimation API
  slug: payment-estimation
- description: 'The Enrollment API manages the trading partner enrollment workflow that providers must complete with payers in order to exchange eligibility, claims, and remittance transactions through Eligible. The '
  name: Eligible Enrollment API
  slug: enrollment
- description: The Payers API exposes the directory of insurance payers supported by Eligible, including payer identifiers, names, supported transaction types, enrollment requirements, and webhook capabilities. Clie
  name: Eligible Payers API
  slug: payers
artifact_total: 13
asyncapis:
- description: ''
  name: Eligible Webhooks
  slug: eligible-webhooks
common:
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eligible-api
- group: company
  title: ''
  type: Website
  url: https://eligible.com/
- group: docs
  title: ''
  type: Documentation
  url: https://eligible.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://eligible.com/reference
- group: company
  title: ''
  type: Blog
  url: https://eligible.com/blog/feed/
- group: operate
  title: ''
  type: Support
  url: https://eligible.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eligible
- group: commercial
  title: ''
  type: Pricing
  url: https://eligible.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://eligible.com/signup
- group: start
  title: ''
  type: Login
  url: https://eligible.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eligible.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eligible.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.eligible.com
- group: auth
  title: ''
  type: Compliance
  url: https://eligible.com/compliance
- group: auth
  href: https://artifacts.apis.io/eligible/security/eligible-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/eligible-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/eligible/security/eligible-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eligible-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/eligible/authentication/eligible-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eligible-authentication.yml
- group: design
  href: https://artifacts.apis.io/eligible/conventions/eligible-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eligible-conventions.yml
- group: design
  href: https://artifacts.apis.io/eligible/errors/eligible-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/eligible-error-codes.yml
- group: design
  href: https://artifacts.apis.io/eligible/lifecycle/eligible-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eligible-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/eligible/conformance/eligible-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eligible-conformance.yml
- group: build
  href: https://artifacts.apis.io/eligible/packages/eligible-packages.yml
  title: ''
  type: Packages
  url: packages/eligible-packages.yml
- group: build
  href: https://artifacts.apis.io/eligible/packages/eligible-packages.yml
  title: ''
  type: SDKs
  url: packages/eligible-packages.yml
- group: design
  href: https://artifacts.apis.io/eligible/components/eligible-components.yml
  title: ''
  type: Components
  url: components/eligible-components.yml
- group: design
  href: https://artifacts.apis.io/eligible/data-model/eligible-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eligible-data-model.yml
- group: start
  href: https://artifacts.apis.io/eligible/sandbox/eligible-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/eligible-sandbox.yml
- group: design
  href: https://artifacts.apis.io/eligible/asyncapi/eligible-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/eligible-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/eligible/plans/eligible-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eligible-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/eligible/rate-limits/eligible-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eligible-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eligible/finops/eligible-finops.yml
  title: ''
  type: FinOps
  url: finops/eligible-finops.yml
- group: agent
  href: https://artifacts.apis.io/eligible/llms/eligible-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eligible-llms.txt
- group: commercial
  href: https://artifacts.apis.io/eligible/terms/eligible-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eligible-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eligible/privacy/eligible-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eligible-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eligible/compliance/eligible-compliance.yml
  title: ''
  type: Attestations
  url: compliance/eligible-compliance.yml
- group: other
  href: https://artifacts.apis.io/eligible/eligibility/eligible-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eligible-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/eligible/data-license/eligible-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eligible-data-license.yml
created: '2024-07-02'
description: Eligible provides insurance billing APIs for healthcare businesses, enabling the integration of insurance billing experiences into healthcare applications. The platform supports eligibility verification, coverage discovery, claims submission and tracking, payment estimation, enrollment, and remittance processing across a large network of US payers.
finops:
- has_sources: true
  method: derived
  name: Eligible Finops
  primary_unit: claim / dollars remitted
  service_category: ''
  slug: eligible-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eligible.png
layout: provider
modified: '2026-08-15'
name: Eligible
nav: Providers
network: true
overview: 'Eligible is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Billing, Eligibility, Healthcare, Insurance, and Claims.


  The Eligible catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Eligible''s developer surface includes documentation, API reference, engineering blog, support, pricing, signup flow, authentication, and 29 more developer resources.'
plans:
- name: Eligible Plans Pricing
  plan_count: 2
  slug: eligible-plans-pricing
- name: Eligible Price Estimates
  plan_count: 0
  slug: eligible-price-estimates
random_paper: 29
rate_limits:
- limit_count: 0
  name: Eligible Rate Limits
  slug: eligible-rate-limits
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 16.6
      score: 23.0
      weight: 0.15
    base: 50.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.8
  coverage:
    artifact_dirs: 30
    catalog_earned: 51.0
    catalog_earned_first_party: 8.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 48.8
    discoverability: 78.6
    operational_transparency: 26.2
  previous_composite: 51.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eligible/eligible-2026-08-17T123412.png
security:
- kind: authentication
  name: Eligible Authentication
  slug: eligible-authentication
  summary_line: apiKey · 5 schemes
- kind: domain-security
  name: Eligible Domain Security
  slug: eligible-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Eligible Trust Center
  slug: eligible-trust-center
  summary_line: HITRUST r2, HITRUST CSF, NIST Cybersecurity Framework v1.1, SOC 2, CAQH CORE Phase I, CAQH CORE Phase II, CAQH CORE Phase III, CAQH CORE Phase IV, EHNAC HNAP, EHNAC CEAP, HIPAA
slug: eligible
tags:
- Billing
- Eligibility
- Healthcare
- Insurance
- Claims
- Health Insurance
website: https://eligible.com/
---
