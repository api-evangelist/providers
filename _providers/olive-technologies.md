---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- group: commercial
  href: https://artifacts.apis.io/olive-technologies/plans/olive-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/olive-technologies-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://olive.app/feed/
- group: company
  title: ''
  type: Website
  url: https://olive.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://olive.app/rfp-pricing/
- group: start
  title: ''
  type: Login
  url: https://dashboard.olive.app/login
- group: company
  title: ''
  type: Blog
  url: https://olive.app/resources/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://olive.app/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://olive.app/privacy/
- group: auth
  href: https://artifacts.apis.io/olive-technologies/security/olive-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olive-technologies-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/olive-technologies/terms/olive-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/olive-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/olive-technologies/privacy/olive-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/olive-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/olive-technologies/eligibility/olive-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/olive-technologies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/olive-technologies/ai-preferences/olive-technologies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/olive-technologies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/olive-technologies/data-license/olive-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/olive-technologies-data-license.yml
created: '2026-07-17'
description: Olive is an AI-native vendor evaluation and technology procurement platform that runs the full RFP lifecycle in a single workspace — from requirements management and stakeholder collaboration through AI-powered comparative vendor scoring and final selection. It maintains vendor intelligence across more than 12,000 vendors and 380+ categories, and is built for IT leaders, procurement teams, and consultancies who need unbiased, structured software sourcing. Olive is a Techstars-backed company; by design it takes no fees from vendors, funding the platform through buyer subscriptions instead. Olive has no public developer API surface — no documentation, SDKs, or API reference are published at this time; this profile captures the company's public web and security posture.
image: https://olive.app/wp-content/uploads/2022/06/Olive_Logo_green_favicon.png
layout: provider
modified: '2026-10-06'
name: Olive Technologies
nav: Providers
network: true
overview: 'Olive Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, RFP, Vendor Management, and Software Evaluation.


  Olive Technologies'' developer surface includes pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Olive Technologies Plans Pricing
  plan_count: 5
  slug: olive-technologies-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 21.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.56
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 20.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/olive-technologies/olive-technologies-2026-08-07T190120.png
security:
- kind: domain-security
  name: Olive Technologies Domain Security
  slug: olive-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: olive-technologies
tags:
- Company
- Procurement
- RFP
- Vendor Management
- Software Evaluation
- Sourcing
- Artificial Intelligence
- Software-as-a-Service
website: https://olive.app/
---
