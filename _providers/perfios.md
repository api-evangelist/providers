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
  url: https://www.perfios.com/
- group: company
  title: ''
  type: About
  url: https://perfios.ai/about-us/
- group: company
  title: ''
  type: Blog
  url: https://perfios.ai/resources/blogs/
- group: operate
  title: ''
  type: Support
  url: https://perfios.ai/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://perfios.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://perfios.ai/terms-of-use/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/perfios
- group: auth
  href: https://artifacts.apis.io/perfios/security/perfios-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/perfios-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://perfios.ai/perfios-trust-center/
- group: auth
  href: https://artifacts.apis.io/perfios/security/perfios-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perfios-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/perfios/terms/perfios-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/perfios-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/perfios/privacy/perfios-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/perfios-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/perfios/compliance/perfios-compliance.yml
  title: ''
  type: Attestations
  url: compliance/perfios-compliance.yml
- group: other
  href: https://artifacts.apis.io/perfios/eligibility/perfios-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/perfios-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/perfios/data-license/perfios-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/perfios-data-license.yml
created: '2026-07-17'
description: 'Perfios is a Bangalore, India-headquartered financial technology (SaaS) company providing an AI-driven operating system for banks, NBFCs, fintechs, and insurers, serving over 1,000 financial institutions globally. Its platform spans four product families: Perfios Analyse (bank statement, ITR, GST, payslip, credit-card and financial-statement analysers), Perfios Verify (KYC/KYB, video KYC, liveness detection, OCR, digital signature and onboarding via OneSDK), Perfios Lens (portfolio monitoring, PFM, credit assessment memos, due diligence), and Perfios Protect (document tamper detection, deepfake detection, and insurance fraud detection). Perfios also runs a digital public infrastructure (DPI) stack for Account Aggregator FIU/FIP roles. Its data-aggregation, decisioning, and verification capabilities are delivered to partners programmatically; public developer documentation is gated behind partner access. Surfaced as a portfolio company of Bessemer Venture Partners.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/perfios.png
layout: provider
modified: '2026-07-20'
name: Perfios
nav: Providers
network: true
overview: 'Perfios is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Financial Services, KYC, and Onboarding.


  Perfios'' developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.4
      score: 11.6
      weight: 0.15
    base: 16.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.88
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/perfios/perfios-2026-09-02T151053.png
security:
- kind: domain-security
  name: Perfios Domain Security
  slug: perfios-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Perfios Trust Center
  slug: perfios-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27701, CSA STAR Level 2
slug: perfios
tags:
- Company
- Fintech
- Financial Services
- KYC
- Onboarding
- Credit Decisioning
- Bank Statement Analysis
- Fraud Prevention
- Account Aggregator
- India
website: https://www.perfios.com/
---
