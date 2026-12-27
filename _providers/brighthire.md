---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/brighthire/plans/brighthire-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brighthire-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/brighthire/security/brighthire-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/brighthire-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/brighthire/security/brighthire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brighthire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brighthire.com/
- group: build
  title: ''
  type: Integrations
  url: https://brighthire.com/product/integrations/
- group: commercial
  title: ''
  type: Pricing
  url: https://brighthire.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.brighthire.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brighthire.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brighthire.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://brighthire.com/blog/
- group: auth
  title: ''
  type: Compliance
  url: https://brighthire.com/compliance-and-security/
- group: commercial
  href: https://artifacts.apis.io/brighthire/terms/brighthire-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brighthire-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brighthire/privacy/brighthire-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brighthire-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brighthire/compliance/brighthire-compliance.yml
  title: ''
  type: Attestations
  url: compliance/brighthire-compliance.yml
- group: other
  href: https://artifacts.apis.io/brighthire/eligibility/brighthire-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brighthire-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brighthire/ai-preferences/brighthire-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brighthire-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brighthire/data-license/brighthire-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brighthire-data-license.yml
created: '2026-07-17'
description: BrightHire is an interview intelligence platform that helps talent and hiring teams run more consistent, equitable, and effective hiring processes. Its AI copilots and agents support the full interview lifecycle — interview planning, AI-assisted screening interviews, automated interview notes and highlights, structured decision support, and interviewer coaching — with deep integrations into applicant tracking systems, video conferencing, and collaboration tools. BrightHire is a closed SaaS product with no public developer API; it exposes value through partner ATS, calendar, and conferencing integrations rather than a documented API surface. Added to the API Evangelist network as an index-ventures portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brighthire.png
layout: provider
modified: '2026-07-18'
name: BrightHire
nav: Providers
network: true
overview: 'BrightHire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Applications, Recruiting, Hiring, and Interview Intelligence.


  BrightHire''s developer surface includes pricing, engineering blog, and 15 more developer resources.'
plans:
- name: BrightHire Plans Pricing
  plan_count: 4
  slug: brighthire-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 18.8
      score: 14.3
      weight: 0.15
    base: 23.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.35
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 22.3
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brighthire/brighthire-2026-07-25T203842.png
security:
- kind: domain-security
  name: BrightHire Domain Security
  slug: brighthire-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: BrightHire Trust Center
  slug: brighthire-trust-center
  summary_line: SOC 2 Type 2, GDPR, CCPA
slug: brighthire
tags:
- Company
- Business Applications
- Recruiting
- Hiring
- Interview Intelligence
- Human Resources
- Talent Acquisition
- Artificial Intelligence
website: https://brighthire.com/
---
