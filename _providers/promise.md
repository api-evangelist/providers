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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.promise-pay.com
- group: operate
  title: ''
  type: Support
  url: https://www.promise-pay.com/faqs
- group: company
  title: ''
  type: Blog
  url: https://www.promise-pay.com/resources
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.promise-pay.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.promise-pay.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/promise/well-known/promise-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/promise-security.txt
- group: agent
  href: https://artifacts.apis.io/promise/well-known/promise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/promise-well-known.yml
- group: auth
  href: https://artifacts.apis.io/promise/security/promise-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/promise-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.promise-pay.com/security
- group: auth
  href: https://artifacts.apis.io/promise/security/promise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promise-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/promise/security/promise-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/promise-trust-center.yml
- group: design
  href: https://artifacts.apis.io/promise/conformance/promise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/promise-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.promise-pay.com/security
- group: commercial
  href: https://artifacts.apis.io/promise/terms/promise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/promise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/promise/privacy/promise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/promise-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/promise/compliance/promise-compliance.yml
  title: ''
  type: Attestations
  url: compliance/promise-compliance.yml
- group: other
  href: https://artifacts.apis.io/promise/eligibility/promise-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/promise-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/promise/ai-preferences/promise-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/promise-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/promise/data-license/promise-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/promise-data-license.yml
created: '2026-07-17'
description: Promise is a government payments and relief-technology company (backed by 8vc) that provides AI-powered automation for state and local government agencies and utilities. Its platform helps agencies distribute relief faster and more securely, verify eligibility and income, audit programs for waste, fraud, and abuse, and offer flexible, AI-driven payment plans that recover revenue. Products include PromiseBenefits (relief-program distribution at scale), PromiseAudit (real-time waste/fraud/abuse detection), PromiseVerified (automated income verification), and PromisePay (AI-driven payment plans for utilities and government). Clients include Washington State, Mississippi, WSSC Water, Louisville Water, and Richmond DPU. Promise exposes no public developer API surface; this profile captures its security, compliance, and web presence.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/promise.png
layout: provider
modified: '2026-07-20'
name: Promise
nav: Providers
network: true
overview: 'Promise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Payments, GovTech, and Relief.


  Promise''s developer surface includes support, engineering blog, and 17 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 13.3
      score: 31.1
      weight: 0.15
    base: 19.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.09
  coverage:
    artifact_dirs: 13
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
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 22.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/promise/promise-2026-10-11T192656.png
security:
- kind: domain-security
  name: Promise Domain Security
  slug: promise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Promise Vulnerability Disclosure
  slug: promise-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Promise Trust Center
  slug: promise-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, PCI DSS
slug: promise
tags:
- Company
- Government
- Payments
- GovTech
- Relief
- Utilities
- Fraud Prevention
- Fintech
website: https://www.promise-pay.com
---
