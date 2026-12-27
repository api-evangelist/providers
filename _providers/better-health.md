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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://joinbetter.com
- group: company
  title: ''
  type: Blog
  url: https://blog.joinbetter.com
- group: operate
  title: ''
  type: Support
  url: https://joinbetter.com/pages/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://joinbetter.com/pages/faq
- group: company
  title: ''
  type: About
  url: https://joinbetter.com/pages/about-us
- group: start
  title: ''
  type: GettingStarted
  url: https://joinbetter.com/pages/how-it-works
- group: company
  title: ''
  type: Careers
  url: https://joinbetter.com/pages/careers
- group: start
  title: ''
  type: SignUp
  url: https://joinbetter.com/account/register
- group: start
  title: ''
  type: Login
  url: https://joinbetter.com/account/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joinbetter.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joinbetter.com/pages/terms-and-conditions
- group: agent
  href: https://artifacts.apis.io/better-health/well-known/better-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/better-health-well-known.yml
- group: agent
  href: https://artifacts.apis.io/better-health/llms/better-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/better-health-llms.txt
- group: auth
  href: https://artifacts.apis.io/better-health/security/better-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/better-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/better-health/terms/better-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/better-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/better-health/privacy/better-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/better-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/better-health/eligibility/better-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/better-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/better-health/ai-preferences/better-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/better-health-ai-preferences.yml
created: '2026-07-17'
description: Better Health (Better Health Supplies) is a modern, direct-to-consumer medical supplier that ships home medical supplies for chronic conditions straight to patients' doorsteps. The company covers diabetes and continuous glucose monitors (CGMs), incontinence, urology and self-catheterization, ostomy, and wound care categories, carrying leading brands and pairing product fulfillment with insurance-benefit navigation and one-on-one peer and clinical support. Better Health operates a Shopify-based storefront at joinbetter.com plus an education-focused community blog, and is backed by General Catalyst. It is cataloged in the API Evangelist network as a healthcare company profile; it publishes a consumer commerce experience rather than a first-party developer API, so this record captures its public web, security, and identity surface.
image: http://joinbetter.com/cdn/shop/files/better-health-bg_1200x1200.png?v=1747645316
layout: provider
modified: '2026-07-18'
name: Better Health
nav: Providers
network: true
overview: 'Better Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Supplies, Diabetes, and CGM.


  Better Health''s developer surface includes engineering blog, support, getting-started guide, signup flow, and 14 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/better-health/better-health-2026-08-07T162333.png
security:
- kind: domain-security
  name: Better Health Domain Security
  slug: better-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: better-health
tags:
- Company
- Healthcare
- Medical Supplies
- Diabetes
- CGM
- Ostomy
- Urology
- Incontinence
- Wound Care
- Direct to Consumer
- E-Commerce
website: https://joinbetter.com
---
