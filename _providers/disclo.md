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
  href: https://artifacts.apis.io/disclo/security/disclo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/disclo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/disclo/security/disclo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/disclo-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.disclo.com/
- group: company
  title: ''
  type: Website
  url: https://www.disclo.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.disclo.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.disclo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.disclo.com/privacy
- group: start
  title: ''
  type: Login
  url: https://secure.disclo.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.disclo.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.disclo.com/resources
- group: commercial
  href: https://artifacts.apis.io/disclo/terms/disclo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/disclo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/disclo/privacy/disclo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/disclo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/disclo/compliance/disclo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/disclo-compliance.yml
- group: other
  href: https://artifacts.apis.io/disclo/eligibility/disclo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/disclo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/disclo/ai-preferences/disclo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/disclo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/disclo/data-license/disclo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/disclo-data-license.yml
created: '2026-07-17'
description: Disclo is a workplace-accommodations software platform that powers end-to-end management of ADA, FMLA, and state-leave requests, medical-certification verification, and the interactive accommodation process for employers. The HIPAA- and SOC 2-compliant portal automates accommodation workflows and compliance documentation, adds AI-assisted medical-certification review (Disclo Verify) and candidate accommodations for recruiting (Disclo Hire), and integrates with 50+ HRIS and ATS systems. Disclo is a private B2B SaaS company backed by Bain Capital Ventures and General Catalyst; it operates a secure customer portal (secure.disclo.com) and does not currently publish a public developer API, SDKs, or OpenAPI. Access is enterprise, demo/sales-led rather than self-serve.
image: https://www.disclo.com/favicon.png
layout: provider
modified: '2026-07-18'
name: Disclo
nav: Providers
network: true
overview: 'Disclo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workplace Accommodations, Disability, Human Resources, and ADA Compliance.


  Disclo''s developer surface includes pricing, support, engineering blog, and 13 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 19.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/disclo/disclo-2026-07-25T212055.png
security:
- kind: domain-security
  name: Disclo Domain Security
  slug: disclo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Disclo Trust Center
  slug: disclo-trust-center
  summary_line: SOC 2, HIPAA
slug: disclo
tags:
- Company
- Workplace Accommodations
- Disability
- Human Resources
- ADA Compliance
- FMLA
- Leave Management
- Medical Certification
- HRIS Integration
- Health Data
website: https://www.disclo.com/
---
