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
  url: https://machinify.com
- group: company
  title: ''
  type: About
  url: https://machinify.com/about/
- group: auth
  title: ''
  type: Compliance
  url: https://machinify.com/compliance/
- group: auth
  href: https://artifacts.apis.io/machinify/security/machinify-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/machinify-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/machinify/security/machinify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/machinify-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://machinify.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://machinify.com/privacy-notice/
- group: operate
  title: ''
  type: Support
  url: https://machinify.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://machinify.com/newsletter-signup/
- group: commercial
  href: https://artifacts.apis.io/machinify/terms/machinify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/machinify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/machinify/privacy/machinify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/machinify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/machinify/compliance/machinify-compliance.yml
  title: ''
  type: Attestations
  url: compliance/machinify-compliance.yml
- group: other
  href: https://artifacts.apis.io/machinify/eligibility/machinify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/machinify-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/machinify/ai-preferences/machinify-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/machinify-ai-preferences.yml
created: '2026-07-17'
description: Machinify is an AI-powered healthcare payment integrity platform that streamlines and automates payment processes for health plans. Its products - Coordinate (claims coordination), Subrogate (subrogation management), Audit (payment audit), Pay (payment processing), and Pharmacy (pharmacy payment integrity) - run on a unified data layer that combines claims and medical records, healthcare foundation models trained on billions of data points, and task-specific AI agents with continuous-improvement feedback loops. Machinify reports 85+ customers including 18 of the top 20 US health plans, coverage of 270 million member lives, and more than $6B in annual cost avoidance and recoveries. The company is backed by Battery Ventures and GV. Machinify does not currently publish a public developer API, SDK, or API reference.
image: https://machinify.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Machinify
nav: Providers
network: true
overview: 'Machinify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Payment Integrity, Health Insurance, and Artificial Intelligence.


  Machinify''s developer surface includes support, signup flow, and 12 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.41
      facet: regulatory
      mean: 16.6
      score: 13.9
      weight: 0.15
    base: 17.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/machinify/machinify-2026-07-25T225816.png
security:
- kind: domain-security
  name: Machinify Domain Security
  slug: machinify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Machinify Trust Center
  slug: machinify-trust-center
  summary_line: HITRUST r2, SOC 2 Type 2, HIPAA, HITECH Act
slug: machinify
tags:
- Company
- Healthcare
- Payment Integrity
- Health Insurance
- Artificial Intelligence
- Claims
- Subrogation
- Pharmacy
website: https://machinify.com
---
