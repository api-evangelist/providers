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
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://wizard.com/press
- group: auth
  href: https://artifacts.apis.io/wizard/security/wizard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wizard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wizard.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.wizard.com/beta
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wizard.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wizard.com/privacy-notice
- group: commercial
  href: https://artifacts.apis.io/wizard/terms/wizard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wizard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wizard/privacy/wizard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wizard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wizard/eligibility/wizard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wizard-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wizard/ai-preferences/wizard-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wizard-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wizard/data-license/wizard-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wizard-data-license.yml
created: '2026-07-17'
description: Wizard is an AI-powered personal shopping agent for consumers. Shoppers describe what they want in natural language and Wizard searches across retailer websites, customer reviews, trusted editorial, and social content to return a tightly curated set of product recommendations, with direct checkout from retailers such as Amazon, Best Buy, Apple, and Target. The company is backed by Accel. As of this enrichment pass Wizard is a consumer-facing web/app product and exposes no public developer API, SDK, documentation, or well-known discovery surface (developer/docs/api subdomains and /.well-known/security.txt all return 404).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wizard.png
layout: provider
modified: '2026-10-06'
name: Wizard
nav: Providers
network: true
overview: 'Wizard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Shopping, E-Commerce, and Artificial Intelligence.


  Wizard''s developer surface includes engineering blog, signup flow, and 9 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.89
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wizard/wizard-2026-09-02T170851.png
security:
- kind: domain-security
  name: Wizard Domain Security
  slug: wizard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wizard
tags:
- Company
- Consumer
- Shopping
- E-Commerce
- Artificial Intelligence
- Shopping Assistant
- Conversational Commerce
website: https://wizard.com/
---
