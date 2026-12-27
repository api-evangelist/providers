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
  type: Website
  url: https://www.upsidefoods.com/
- group: company
  title: ''
  type: Blog
  url: https://upsidefoods.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://upsidefoods.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upsidefoods.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upsidefoods.com/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/upsidefoods/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/upsidefoods/
- group: agent
  href: https://artifacts.apis.io/upside-foods/llms/upside-foods-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upside-foods-llms.txt
- group: auth
  href: https://artifacts.apis.io/upside-foods/security/upside-foods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upside-foods-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/upside-foods/terms/upside-foods-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/upside-foods-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/upside-foods/privacy/upside-foods-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/upside-foods-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/upside-foods/eligibility/upside-foods-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/upside-foods-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/upside-foods/ai-preferences/upside-foods-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/upside-foods-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/upside-foods/data-license/upside-foods-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/upside-foods-data-license.yml
created: '2026-07-17'
description: UPSIDE Foods is a cultivated meat company that grows real chicken directly from animal cells instead of raising and slaughtering animals. Starting from a master cell bank derived from a single heritage-breed chicken egg, cells are fed vitamins, minerals, and nutrients and grown in cultivator tanks, becoming cultivated chicken in about three weeks. The company supplies cultivated chicken to foodservice partners and is backed by SoftBank Vision Fund and Threshold Ventures. UPSIDE Foods publishes no public API, developer portal, or machine-readable interfaces as of July 2026.
image: https://upsidefoods.com/wp-content/themes/bravestar/images/apple-touch-icon.png
layout: provider
modified: '2026-07-21'
name: UPSIDE Foods
nav: Providers
network: true
overview: 'UPSIDE Foods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Food, Cultivated Meat, and Alternative Protein.


  UPSIDE Foods'' developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.5
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.5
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
screenshot: https://apis.io/screenshots/upside-foods/upside-foods-2026-09-02T165124.png
security:
- kind: domain-security
  name: UPSIDE Foods Domain Security
  slug: upside-foods-domain-security
  summary_line: TLSv1.3 · DMARC
slug: upside-foods
tags:
- Company
- Consumer
- Food
- Cultivated Meat
- Alternative Protein
- Biotechnology
- Food Service
website: https://www.upsidefoods.com/
---
