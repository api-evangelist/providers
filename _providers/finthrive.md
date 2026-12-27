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
api_count: 1
apis:
- description: The FinThrive API, published through a Microsoft Azure API Management instance. The developer portal at api-portal.nthrive.com is publicly reachable and describes auto-generated API documentation, mul
  name: FinThrive API
  slug: finthrive-api
artifact_total: 6
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://finthrive.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://finthrive.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-portal.nthrive.com/
- group: start
  title: ''
  type: Login
  url: https://finthrive.com/product-login
- group: operate
  title: ''
  type: Support
  url: https://finthrive.my.site.com/portal/s/
- group: company
  title: ''
  type: Blog
  url: https://finthrive.com/resources?content_type=blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finthrive.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finthrive.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://finthrive.com/security-and-data-trust-center
- group: operate
  title: ''
  type: Contact
  url: https://finthrive.com/contact-us
- group: auth
  href: https://artifacts.apis.io/finthrive/security/finthrive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finthrive-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/finthrive/security/finthrive-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/finthrive-trust-center.yml
- group: design
  href: https://artifacts.apis.io/finthrive/conformance/finthrive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finthrive-conformance.yml
- group: design
  href: https://artifacts.apis.io/finthrive/lifecycle/finthrive-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/finthrive-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/finthrive/llms/finthrive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finthrive-llms.txt
- group: commercial
  href: https://artifacts.apis.io/finthrive/plans/finthrive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finthrive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/finthrive/rate-limits/finthrive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/finthrive-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/finthrive/terms/finthrive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finthrive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finthrive/privacy/finthrive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finthrive-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/finthrive/compliance/finthrive-compliance.yml
  title: ''
  type: Attestations
  url: compliance/finthrive-compliance.yml
- group: other
  href: https://artifacts.apis.io/finthrive/eligibility/finthrive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/finthrive-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/finthrive/ai-preferences/finthrive-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/finthrive-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/finthrive/data-license/finthrive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/finthrive-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: FinThrive's Azure API Management developer portal at api-portal.nthrive.com loads for anyone, but its own catalog endpoint /mapi/apis?api-version=2022-08-01 returns {"value":[],"count":0} to an anonymous caller — the API and product list is only populated after an Azure Active Directory or FinThrive-issued evaluation sign-in, so the contract behind the live gateway at api.finthrive.com is never public.
  evidence:
  - status: 200
    url: https://api-portal.nthrive.com/mapi/apis?api-version=2022-08-01
  - status: 200
    url: https://api-portal.nthrive.com/mapi/products?api-version=2022-08-01
  - status: 404
    url: https://api.finthrive.com/openapi.json
  - status: 404
    url: https://finthrive.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-08-12'
description: FinThrive is a healthcare revenue cycle management (RCM) technology company serving hospitals, health systems, ambulatory and physician practices, payers, life sciences organizations and channel partners across the United States. Formed from the 2022 rebrand of nThrive and the acquisition of TransUnion Healthcare, FinThrive sells a SaaS platform spanning patient access (Access Coordinator, Virtual Intake, Insurance Discover), revenue integrity (CDM Management, Revenue Capture, Knowledge Source), revenue optimization (Claims Manager, Contract Manager, A/R Optimizer), analytics (FinThrive Analyze), education (FinThrive Learn) and agentic AI automation, all built on FinThrive Fusion, its unified data-intelligence and integration layer. It operates a production Azure API Management gateway at api.finthrive.com (aliased as api.nthrive.com) with a public developer portal at api-portal.nthrive.com, but every API and product listed there is visible only after an Azure Active Directory
  or FinThrive-issued evaluation sign-in, so no machine-readable contract is published to the public.
image: https://finthrive.com/hs-fs/hubfs/social-suggested-images/finthrive.comhubfsFinThrive_primary_logo_TM_darkBG_RGB_400x60%5B82%5D.png
layout: provider
modified: '2026-10-06'
name: FinThrive
nav: Providers
network: true
overview: 'FinThrive is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Revenue Cycle Management, Health IT, and Claims.


  FinThrive''s developer surface includes support, engineering blog, and 21 more developer resources.'
plans:
- name: FinThrive Plans Pricing
  plan_count: 0
  slug: finthrive-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: FinThrive Rate Limits
  slug: finthrive-rate-limits
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 16.6
      score: 17.0
      weight: 0.15
    base: 23.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.03
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/finthrive/finthrive-2026-09-02T145514.png
security:
- kind: authentication
  name: FinThrive Authentication
  slug: finthrive-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: FinThrive Domain Security
  slug: finthrive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: FinThrive Trust Center
  slug: finthrive-trust-center
  summary_line: SOC, HITRUST, NIST CSF, EHNAC
slug: finthrive
tags:
- Company
- Healthcare
- Revenue Cycle Management
- Health IT
- Claims
- Billing
- Payments
- Insurance
- Patient Access
- Analytics
- Software-as-a-Service
- United States
website: https://finthrive.com/
---
