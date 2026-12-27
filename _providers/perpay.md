---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Internal REST API that powers checkout on the Perpay Marketplace. Handles product ordering, spending-limit enforcement, and installment plan creation for approved consumers. Access is limited to Perpa
  name: Perpay Marketplace Checkout API
  slug: perpay-marketplace-checkout-api
- description: REST integration layer built on Pinwheel's payroll connectivity API. Supports direct-deposit switching, income and employment verification, and real-time confirmation of paycheck routing updates for 1
  name: Perpay Payroll Direct-Deposit API
  slug: perpay-payroll-direct-deposit-api
- description: Internal API that submits on-time payment history and spending-limit data to Experian, TransUnion, and Equifax for credit-building purposes. Governed by FCRA requirements.
  name: Perpay Credit Reporting API
  slug: perpay-credit-reporting-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/perpay/security/perpay-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/perpay-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/perpay/security/perpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perpay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.perpay.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.perpay.com/en/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Perpay
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/perpay
- group: commercial
  title: ''
  type: TermsOfService
  url: https://perpay.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://perpay.com/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/perpay/plans/perpay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/perpay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/perpay/rate-limits/perpay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/perpay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/perpay/finops/perpay-finops.yml
  title: ''
  type: FinOps
  url: finops/perpay-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.perpay.com/
- group: company
  href: https://artifacts.apis.io/perpay/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/perpay/json-ld/perpay-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/perpay-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/perpay/terms/perpay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/perpay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/perpay/privacy/perpay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/perpay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/perpay/compliance/perpay-compliance.yml
  title: ''
  type: Attestations
  url: compliance/perpay-compliance.yml
- group: other
  href: https://artifacts.apis.io/perpay/eligibility/perpay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/perpay-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/perpay/data-license/perpay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/perpay-data-license.yml
created: '2026-06-13'
description: Perpay is a buy-now-pay-later and credit-building platform that lets consumers shop and pay via automatic payroll deductions. Its internal REST platform supports marketplace checkout, installment plan creation, payroll direct-deposit switching (via Pinwheel), identity and income verification, and credit-bureau reporting to Experian, TransUnion, and Equifax. Perpay operates a closed marketplace — third-party merchant checkout integration is not publicly available; API access is reserved for Perpay's own products and vetted partners.
finops:
- has_sources: true
  method: generated
  name: Perpay Finops
  primary_unit: ''
  service_category: Fintech
  slug: perpay-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/perpay.png
jsonld:
- class_count: 0
  name: Perpay Context
  property_count: 7
  slug: perpay-context
layout: provider
modified: '2026-06-13'
name: Perpay
nav: Providers
network: true
overview: 'Perpay is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Buy Now Pay Later, Credit Building, Payroll Deduction, and Payments.


  The Perpay catalog on APIs.io includes 1 JSON-LD context.


  Perpay''s developer surface includes GitHub presence, engineering blog, and 17 more developer resources.'
plans:
- name: Perpay Plans Pricing
  plan_count: 1
  slug: perpay-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: Perpay Rate Limits
  slug: perpay-rate-limits
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 19.5
      score: 17.3
      weight: 0.15
    base: 22.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.22
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 0.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 16.3
    discoverability: 71.4
    operational_transparency: 9.5
  previous_composite: 22.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/perpay/perpay-2026-06-20T191609.png
security:
- kind: domain-security
  name: Perpay Domain Security
  slug: perpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Perpay Trust Center
  slug: perpay-trust-center
  summary_line: SOC 2, ISO 27001
slug: perpay
tags:
- Fintech
- Buy Now Pay Later
- Credit Building
- Payroll Deduction
- Payments
- Consumer Finance
website: https://www.perpay.com
---
