---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://tartanhq.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.tartanhq.com
- group: start
  title: ''
  type: SignUp
  url: https://console.tartanhq.com/common-signup
- group: company
  title: ''
  type: Blog
  url: https://www.tartanhq.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tartanhq.com/product-update
- group: operate
  href: https://artifacts.apis.io/tartanhq/changelog/tartanhq-changelog.yml
  title: Product-update changelog (structured)
  type: ChangeLog
  url: changelog/tartanhq-changelog.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tartanhq.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tartanhq.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.tartanhq.com/contact-us
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.tartanhq.com/trust-center
- group: auth
  title: ''
  type: Compliance
  url: https://www.tartanhq.com/security
- group: agent
  href: https://artifacts.apis.io/tartanhq/llms/tartanhq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tartanhq-llms.txt
- group: auth
  href: https://artifacts.apis.io/tartanhq/security/tartanhq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tartanhq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tartanhq/security/tartanhq-trust-center.yml
  title: Compliance & certifications (ISO 27001, ISO 27701, SOC 2 Type II)
  type: TrustCenter
  url: security/tartanhq-trust-center.yml
- group: design
  href: https://artifacts.apis.io/tartanhq/conformance/tartanhq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tartanhq-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/tartanhq/terms/tartanhq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tartanhq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tartanhq/privacy/tartanhq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tartanhq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tartanhq/compliance/tartanhq-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tartanhq-compliance.yml
- group: other
  href: https://artifacts.apis.io/tartanhq/eligibility/tartanhq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tartanhq-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tartanhq/ai-preferences/tartanhq-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tartanhq-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tartanhq/data-license/tartanhq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tartanhq-data-license.yml
created: '2026-07-17'
description: Tartan (TartanHQ) is an India-based enterprise automation and verification-infrastructure company that unifies fragmented business systems (HRIS, ERP, CRM, government/regulatory sources) behind a single set of APIs and AI agents. Its core products are HyperSync (real-time income, identity, and employment data across 80+ systems), HyperVerify (a unified suite for identity, employment, and business verification), and HyperApps (AI agents that run onboarding, underwriting, and verification workflows end to end). Tartan ships a broad verification catalog — Aadhaar, PAN, UPI, GST, ITR, bank-account, DigiLocker, employment/EPFO, address, and document-OCR checks — serving banking, lending, insurance, HR-tech, and travel customers to speed KYC/KYB, reduce fraud, and keep records continuously current. Backed by 500 Global.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tartanhq.png
layout: provider
modified: '2026-07-21'
name: TartanHQ
nav: Providers
network: true
overview: 'TartanHQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Verification, Identity, KYC, and KYB.


  TartanHQ''s developer surface includes signup flow, engineering blog, changelog, support, and 17 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 16.6
      score: 18.0
      weight: 0.15
    base: 20.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.97
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 21.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tartanhq/tartanhq-2026-09-02T162547.png
security:
- kind: domain-security
  name: TartanHQ Domain Security
  slug: tartanhq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: TartanHQ Trust Center
  slug: tartanhq-trust-center
  summary_line: ISO 27001, ISO 27701, SOC 2 Type II
slug: tartanhq
tags:
- Company
- Verification
- Identity
- KYC
- KYB
- Financial Services
- Insurance
- Human Resources
- Lending
- API Infrastructure
- Fintech
- India
website: https://tartanhq.com
---
