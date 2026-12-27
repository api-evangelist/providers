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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/posha/security/posha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/posha-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.posha.com/
- group: company
  title: ''
  type: About
  url: https://www.posha.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.posha.com/stories
- group: operate
  title: ''
  type: Support
  url: https://www.posha.com/posha-circle-membership-help-center
- group: commercial
  title: ''
  type: Pricing
  url: https://www.posha.com/private-chef
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.posha.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.posha.com/terms-of-use
- group: agent
  href: https://artifacts.apis.io/posha/llms/posha-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/posha-llms.txt
- group: commercial
  href: https://artifacts.apis.io/posha/terms/posha-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/posha-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/posha/privacy/posha-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/posha-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/posha/eligibility/posha-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/posha-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/posha/ai-preferences/posha-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/posha-ai-preferences.yml
created: '2026-07-17'
description: Posha (formerly Nymble) is a consumer robotics company that makes an autonomous countertop kitchen robot which cooks fresh, home-style meals from raw ingredients across 1,000+ recipes. The device combines robotics, computer-vision cameras, automated heat, timing and stirring control, and culinary AI, paired with an iOS/Android companion app for real-time monitoring and recipe control. Backed by Accel, Posha is a consumer hardware and appliance product with a companion mobile app; it does not publish a public developer API, SDK, or webhook surface. Added to the API Evangelist network as a portfolio-company lead and enriched with real, verifiable public properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/posha.png
layout: provider
modified: '2026-07-20'
name: Posha
nav: Providers
network: true
overview: 'Posha is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Kitchen Robotics, Home Automation, and Cooking.


  Posha''s developer surface includes engineering blog, support, pricing, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.78
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/posha/posha-2026-09-02T151817.png
security:
- kind: domain-security
  name: Posha Domain Security
  slug: posha-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: posha
tags:
- Company
- Consumer
- Kitchen Robotics
- Home Automation
- Cooking
- Culinary AI
- Consumer Hardware
- Robotics
- Appliances
website: https://www.posha.com/
---
