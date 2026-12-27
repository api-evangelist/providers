---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/patientfi/rate-limits/patientfi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/patientfi-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/patientfi/security/patientfi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patientfi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://patientfi.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.patientfi.com/
- group: operate
  title: ''
  type: Support
  url: https://provider.patientfi.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://provider.patientfi.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://app.patientfi.com/v2/admin/login
- group: start
  title: ''
  type: SignUp
  url: https://patientfi.com/book-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://patientfi.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://patientfi.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PatientFi
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.patientfi.com/
- group: build
  title: ''
  type: Integrations
  url: https://patientfi.com/partners/
- group: agent
  href: https://artifacts.apis.io/patientfi/llms/patientfi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/patientfi-llms.txt
- group: build
  href: https://artifacts.apis.io/patientfi/packages/patientfi-packages.yml
  title: ''
  type: Packages
  url: packages/patientfi-packages.yml
- group: commercial
  href: https://artifacts.apis.io/patientfi/plans/patientfi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/patientfi-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://patientfi.com/lending-partners
- group: design
  href: https://artifacts.apis.io/patientfi/conformance/patientfi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/patientfi-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/patientfi/terms/patientfi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/patientfi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/patientfi/privacy/patientfi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/patientfi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/patientfi/eligibility/patientfi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/patientfi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/patientfi/ai-preferences/patientfi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/patientfi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/patientfi/data-license/patientfi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/patientfi-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: PatientFi advertises "open APIs" on patientfi.com/enterprise/ and ships native in-workflow integrations with Nextech, PatientNow and ModMed, but no developer surface is published at all — developer.patientfi.com, docs.patientfi.com and api.patientfi.com do not exist in DNS, there is no /pricing/ or /developers/ page in the site sitemap, and the only route to the API is the "Book a Demo" enterprise partnership form.
  evidence:
  - status: 200
    url: https://patientfi.com/enterprise/
  - status: 0
    url: https://developer.patientfi.com/
  - status: 0
    url: https://docs.patientfi.com/
  - status: 0
    url: https://api.patientfi.com/
  - status: 200
    url: https://patientfi.com/book-a-demo/
  reason: sales-gate
  state: gated
created: '2026-08-26'
description: PatientFi is an Irvine, California patient-financing company that lets healthcare practices offer patients pay-over-time plans for elective and medical procedures — aesthetics and plastic surgery, medspa, cosmetic dental, fertility, audiology and hair restoration. Practices enroll as partnered providers, send patients an application link by SMS or from their own website, and issue a "transaction" against an approved patient spending limit; the practice is funded within one to three business days while the patient repays a bank-originated loan. Approvals reach $60,000 across the full credit spectrum through a waterfall of bank and credit-union lending partners. PatientFi markets "open APIs" for enterprise practice-management integrations and ships native in-workflow integrations with Nextech, PatientNow and ModMed plus redirect integrations with Symplast and Aesthetic Record, but publishes no public developer portal, API reference or machine-readable specification — API access
  is arranged through an enterprise partnership.
image: https://patientfi.com/wp-content/uploads/2022/01/PatientFi-Primary-Logo-Laguna-1@2x.png
layout: provider
modified: '2026-08-26'
name: PatientFi
nav: Providers
network: true
overview: 'PatientFi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare Financing, Patient Financing, Consumer Lending, Point of Sale Financing, and Buy Now Pay Later.


  PatientFi''s developer surface includes engineering blog, support, signup flow, pricing, and 19 more developer resources.'
plans:
- name: PatientFi Plans Pricing
  plan_count: 2
  slug: patientfi-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: PatientFi Rate Limits
  slug: patientfi-rate-limits
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 19.5
      score: 18.3
      weight: 0.15
    base: 22.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.28
  coverage:
    artifact_dirs: 18
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 22.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa-cpra
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/patientfi/patientfi-2026-09-02T150915.png
security:
- kind: domain-security
  name: PatientFi Domain Security
  slug: patientfi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PatientFi Trust Center
  slug: patientfi-trust-center
  summary_line: trust center published
slug: patientfi
tags:
- Healthcare Financing
- Patient Financing
- Consumer Lending
- Point of Sale Financing
- Buy Now Pay Later
- Fintech
- Payments
- Embedded Finance
- Aesthetics
- Plastic Surgery
- Med Spa
- Cosmetic Dental
- Fertility
- Audiology
- Practice Management
website: https://patientfi.com/
---
