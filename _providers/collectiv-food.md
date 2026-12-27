---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  type: Website
  url: https://collectivfood.com/
- group: operate
  title: ''
  type: Support
  url: https://collectivfood.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://collectivfood.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://collectivfood.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/collectiv-food/security/collectiv-food-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/collectiv-food-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/collectiv-food/terms/collectiv-food-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/collectiv-food-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/collectiv-food/privacy/collectiv-food-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/collectiv-food-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/collectiv-food/eligibility/collectiv-food-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/collectiv-food-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/collectiv-food/ai-preferences/collectiv-food-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/collectiv-food-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/collectiv-food/data-license/collectiv-food-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/collectiv-food-data-license.yml
created: '2026-07-17'
description: Collectiv Food is a next-generation B2B food wholesaler serving professional kitchens across the UK and France. Launched in London in 2022, it combines collective buying power, consolidated deliveries, and direct sourcing through a shortened, patented supply-chain model to supply restaurants, hotels, and caterers with meat, fish, plant-based proteins, dairy, produce, dry and frozen goods, and prepared items. The company emphasizes traceability, responsible sourcing, and sustainability, and is B-Corp certified with an EcoVadis Gold rating. It was surfaced as a portfolio company of Partech and added to the API Evangelist network for enrichment; no public API or developer portal is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/collectiv-food.png
layout: provider
modified: '2026-07-18'
name: Collectiv Food
nav: Providers
network: true
overview: 'Collectiv Food is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Applicative Saas, Food, Food Wholesale, and Food Distribution.


  Collectiv Food''s developer surface includes support and 9 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/collectiv-food/collectiv-food-2026-07-25T210046.png
security:
- kind: domain-security
  name: Collectiv Food Domain Security
  slug: collectiv-food-domain-security
  summary_line: TLSv1.3 · DMARC
slug: collectiv-food
tags:
- Company
- Applicative Saas
- Food
- Food Wholesale
- Food Distribution
- Supply Chain
- Food Tech
- Sustainability
- B2B
website: https://collectivfood.com/
---
