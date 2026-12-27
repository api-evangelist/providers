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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/moritz/plans/moritz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moritz-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.moritzlegal.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.moritzlegal.com/
- group: other
  title: ''
  type: Services
  url: https://www.moritzlegal.com/services
- group: commercial
  title: ''
  type: Pricing
  url: https://www.moritzlegal.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.moritzlegal.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moritzlegal.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moritzlegal.com/privacy
- group: auth
  href: https://artifacts.apis.io/moritz/security/moritz-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/moritz-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/moritz/security/moritz-trust-center.yml
  title: ''
  type: Compliance
  url: security/moritz-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/moritz/security/moritz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moritz-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/moritz/terms/moritz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moritz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moritz/privacy/moritz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moritz-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moritz/compliance/moritz-compliance.yml
  title: ''
  type: Attestations
  url: compliance/moritz-compliance.yml
- group: other
  href: https://artifacts.apis.io/moritz/eligibility/moritz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moritz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/moritz/ai-preferences/moritz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/moritz-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/moritz/data-license/moritz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moritz-data-license.yml
created: '2026-07-17'
description: Moritz is an AI-native law firm delivering commercial, corporate, and employment legal work with same-day turnaround at transparent flat-rate pricing. Founded in 2025 by Pamir Ehsas (former outside counsel to OpenAI and Google) and Stefan Mandaric (ex-Fulbright scholar at MIT), the firm uses AI to complete roughly 80% of the work (intake and first draft) with 50+ contracted co-counsel lawyers finalizing every matter. Moritz operates across the EU, US, and Australia and reports having supported more than 100 companies in closing agreements representing over $2B in aggregate contract value. It is a Y Combinator (Winter 2026) company that raised a $9M seed round backed by 20VC, the Urban Innovation Fund, and 20 unicorn founders. Moritz is a legal-services company; it does not currently publish a public API or developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moritz.png
layout: provider
modified: '2026-10-06'
name: Moritz
nav: Providers
network: true
overview: 'Moritz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Law Firms, and Artificial Intelligence.


  Moritz''s developer surface includes engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Moritz Plans Pricing
  plan_count: 5
  slug: moritz-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 24.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.88
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 23.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moritz/moritz-2026-08-07T184304.png
security:
- kind: domain-security
  name: Moritz Domain Security
  slug: moritz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Moritz Trust Center
  slug: moritz-trust-center
  summary_line: SOC 2 Type 2, ISO 27001, GDPR
slug: moritz
tags:
- Company
- Legal
- Legal Tech
- Law Firms
- Artificial Intelligence
- Contracts
- Y Combinator
website: https://www.moritzlegal.com/
---
