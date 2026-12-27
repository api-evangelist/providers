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
- group: auth
  href: https://artifacts.apis.io/natures-fynd/security/natures-fynd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/natures-fynd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.naturesfynd.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thefyndergroup.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thefyndergroup.com/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/natures-fynd/terms/natures-fynd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/natures-fynd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/natures-fynd/privacy/natures-fynd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/natures-fynd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/natures-fynd/eligibility/natures-fynd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/natures-fynd-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/natures-fynd/ai-preferences/natures-fynd-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/natures-fynd-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/natures-fynd/data-license/natures-fynd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/natures-fynd-data-license.yml
created: '2026-07-17'
description: Nature's Fynd is the consumer food brand of The Fynder Group, a fermentation biotechnology company that grows a complete protein (Fy Protein) from an extremophile fungus originally discovered in the geothermal springs of Yellowstone National Park. The Fynder Group operates as the central R&D, fermentation, and scaled-manufacturing hub behind Fynder Ingredients (specialty food and beverage ingredients), FynderBio (oral biopharmaceuticals), and Hydefy (bio-based performance materials). Nature's Fynd sells meat- and dairy-alternative consumer foods made from Fy Protein. Backed by SoftBank Vision Fund and added to the API Evangelist network as a company profile; as of this enrichment pass the company publishes no public API, developer portal, or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/natures-fynd.png
layout: provider
modified: '2026-07-20'
name: Nature's Fynd
nav: Providers
network: true
overview: Nature's Fynd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Food, Biotechnology, and Fermentation.
random_paper: 8
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.72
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/natures-fynd/natures-fynd-2026-08-07T184707.png
security:
- kind: domain-security
  name: Nature's Fynd Domain Security
  slug: natures-fynd-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: natures-fynd
tags:
- Company
- Consumer
- Food
- Biotechnology
- Fermentation
- Alternative Protein
- Manufacturing
website: https://www.naturesfynd.com
---
