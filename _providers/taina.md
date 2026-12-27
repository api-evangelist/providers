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
  band: agent-aware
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Gated REST API that lets financial institutions with their own KYC/onboarding process programmatically submit W-series forms, CRS self-certifications, and supporting documents for validation; receive '
  name: TAINA Tax Form API
  slug: taina-tax-form-api
artifact_total: 4
asyncapis:
- description: ''
  name: Taina Tax Form Webhooks
  slug: taina-tax-form-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/taina/security/taina-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taina-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.taina.tech
- group: operate
  title: ''
  type: Support
  url: https://www.taina.tech/contact
- group: company
  title: ''
  type: Blog
  url: https://www.taina.tech/resources-news-and-awards
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.taina.tech/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.taina.tech/privacy-and-gdpr-policy
- group: auth
  href: https://artifacts.apis.io/taina/conformance/taina-conformance.yml
  title: ''
  type: Compliance
  url: conformance/taina-conformance.yml
- group: design
  href: https://artifacts.apis.io/taina/conformance/taina-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taina-conformance.yml
- group: auth
  href: https://artifacts.apis.io/taina/security/taina-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/taina-trust-center.yml
- group: design
  href: https://artifacts.apis.io/taina/asyncapi/taina-tax-form-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/taina-tax-form-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/taina/llms/taina-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taina-llms.txt
- group: commercial
  href: https://artifacts.apis.io/taina/terms/taina-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/taina-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/taina/privacy/taina-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/taina-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/taina/compliance/taina-compliance.yml
  title: ''
  type: Attestations
  url: compliance/taina-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/taina/data-license/taina-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/taina-data-license.yml
created: '2026-07-17'
description: TAINA Technology provides a fully automated, AI-driven regulatory tax compliance platform that validates and manages IRS W-series forms, CRS self-certifications, FATCA, CARF, and withholding tax documentation for banks, asset managers, and other financial institutions. Its Tax Form API lets institutions programmatically submit forms and supporting documents for validation, receive results and status codes via real-time webhooks, and retrieve preview and signed PDFs for electronic signature, deployed either embedded into an existing onboarding journey or as a standalone hosted portal. The platform adds OCR of scanned forms, intermediary structure management, and ongoing compliance monitoring.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/taina.png
layout: provider
modified: '2026-07-21'
name: Taina
nav: Providers
network: true
overview: 'Taina is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tax Compliance, RegTech, FATCA, and CRS.


  The Taina catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Taina''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 5
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 29.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 30.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/taina/taina-2026-09-02T162458.png
security:
- kind: domain-security
  name: Taina Domain Security
  slug: taina-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Taina Trust Center
  slug: taina-trust-center
  summary_line: ISO 27001
slug: taina
tags:
- Company
- Tax Compliance
- RegTech
- FATCA
- CRS
- Tax Forms
- Financial Services
- Withholding Tax
- Onboarding
website: https://www.taina.tech
---
