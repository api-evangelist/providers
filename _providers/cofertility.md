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
  url: https://cofertility.com/
- group: company
  title: ''
  type: About
  url: https://www.cofertility.com/why-cofertility
- group: company
  title: ''
  type: Blog
  url: https://www.cofertility.com/learn
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cofertility.com/family/pricing
- group: start
  title: ''
  type: SignUp
  url: https://match.cofertility.com/
- group: start
  title: ''
  type: Login
  url: https://match.cofertility.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.cofertility.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cofertility.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cofertility.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/cofertility/llms/cofertility-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cofertility-llms.txt
- group: auth
  href: https://artifacts.apis.io/cofertility/security/cofertility-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cofertility-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cofertility/terms/cofertility-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cofertility-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cofertility/privacy/cofertility-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cofertility-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cofertility/eligibility/cofertility-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cofertility-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cofertility/ai-preferences/cofertility-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cofertility-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cofertility/data-license/cofertility-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cofertility-data-license.yml
created: '2026-07-17'
description: Cofertility is a human-centered fertility and family-building platform built around an egg-sharing model. Through its Split program, women can freeze their eggs at no cost when they donate half of the retrieved eggs to another family who cannot otherwise conceive; its Keep program offers self-funded egg freezing at a discount where members retain all of their eggs. On the family-building side, Cofertility matches intended parents (including LGBTQ+ families and single parents) with fresh and frozen egg donors, working with 225+ clinic partners nationwide and a donor community spanning 270+ ethnicities. Founded by Lauren Makler, the company operates a consumer web platform (match.cofertility.com) plus an extensive fertility education library. It is a consumer health company with no public developer API or programmatic surface at this time; this profile captures its public web properties and posture.
image: https://www.cofertility.com/wp-content/uploads/2025/12/cofertility-website-image-2x-scaled.jpg
layout: provider
modified: '2026-07-18'
name: Cofertility
nav: Providers
network: true
overview: 'Cofertility is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fertility, Health, and Femtech.


  Cofertility''s developer surface includes engineering blog, pricing, signup flow, support, and 12 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.38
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.4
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
screenshot: https://apis.io/screenshots/cofertility/cofertility-2026-07-25T205954.png
security:
- kind: domain-security
  name: Cofertility Domain Security
  slug: cofertility-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cofertility
tags:
- Company
- Consumer
- Fertility
- Health
- Femtech
- Egg Freezing
- Egg Donation
- Family Building
- Reproductive Health
website: https://cofertility.com/
---
