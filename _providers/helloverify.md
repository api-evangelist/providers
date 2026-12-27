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
- group: auth
  href: https://artifacts.apis.io/helloverify/security/helloverify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helloverify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.helloverify.com
- group: company
  title: ''
  type: About
  url: https://www.helloverify.com/en/about
- group: company
  title: ''
  type: Blog
  url: https://www.helloverify.com/en/blog
- group: operate
  title: ''
  type: Support
  url: https://www.helloverify.com/en/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.helloverify.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.helloverify.com/en/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/helloverify
- group: agent
  href: https://artifacts.apis.io/helloverify/llms/helloverify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/helloverify-llms.txt
- group: design
  href: https://artifacts.apis.io/helloverify/conformance/helloverify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/helloverify-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.helloverify.com/en/technology
- group: auth
  href: https://artifacts.apis.io/helloverify/security/helloverify-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/helloverify-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/helloverify/terms/helloverify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/helloverify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/helloverify/privacy/helloverify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/helloverify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/helloverify/eligibility/helloverify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/helloverify-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/helloverify/data-license/helloverify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/helloverify-data-license.yml
created: '2026-07-17'
description: HelloVerify is India's leading background verification (BGV) and employee screening company, delivering fast, accurate, and compliant primary-source verification for employment, education, healthcare credentialing, immigration, and enterprise workforce programs. The platform has completed 20M+ verifications for 2000+ organizations across 120+ countries, offering AI-powered background checks, customer KYC with identity and liveness, vendor due diligence (Certifier), and instant messaging-based verification (HelloV). HelloVerify operates an audited information-security and compliance program (ISO/IEC 27001, ISO/IEC 27701, ISO 9001, ISO 22301, Cyber Essentials, GDPR) and serves regulators, enterprises, SMBs, and applicants worldwide. Added to the API Evangelist network as a dcvc portfolio company; no public developer API surface is currently published.
image: https://www.helloverify.com/assets/og/og-default.png
layout: provider
modified: '2026-07-19'
name: HelloVerify
nav: Providers
network: true
overview: 'HelloVerify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Background Verification, Employee Screening, Identity Verification, and KYC.


  HelloVerify''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 18.8
      score: 22.2
      weight: 0.15
    base: 17.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helloverify/helloverify-2026-07-25T220943.png
security:
- kind: domain-security
  name: HelloVerify Domain Security
  slug: helloverify-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: HelloVerify Trust Center
  slug: helloverify-trust-center
  summary_line: ISO/IEC 27001:2022, ISO/IEC 27701:2019, ISO 9001:2015, ISO 22301:2019, Cyber Essentials, Cyber Essentials Plus, GDPR
slug: helloverify
tags:
- Company
- Background Verification
- Employee Screening
- Identity Verification
- KYC
- Primary Source Verification
- Compliance
- Human Resources
website: https://www.helloverify.com
---
