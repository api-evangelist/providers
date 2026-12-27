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
  href: https://artifacts.apis.io/sonans/security/sonans-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonans-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sonans.ai
- group: start
  title: ''
  type: SignUp
  url: https://app.sonans.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sonans.ai/privacy/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sonans.ai/tos/tos.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sonans/
- group: commercial
  href: https://artifacts.apis.io/sonans/terms/sonans-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sonans-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sonans/privacy/sonans-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sonans-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sonans/eligibility/sonans-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sonans-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sonans/ai-preferences/sonans-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sonans-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sonans/data-license/sonans-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sonans-data-license.yml
created: '2026-07-17'
description: Sonans is an AI software company building an intelligence layer for fashion merchandising. Its collaborative AI agents replace manual coordination with autonomous workflows that bridge buying decisions and cross-functional execution, turning raw design sketches and purchase orders into production-ready assets including photorealistic product imagery, marketing copy, and catalog data synchronized across ERPs, Shopify, and B2B commerce platforms. Sonans serves fashion brands and designers (streamlining design cycles, asset enrichment, and multi-channel product launches) as well as retailers and merchants (automating assortment planning, catalog enrichment, and inventory management). The company is backed by 500 Global. As of this enrichment pass Sonans operates a web application at app.sonans.ai but publishes no public API, developer portal, or developer documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sonans.png
layout: provider
modified: '2026-07-21'
name: Sonans
nav: Providers
network: true
overview: 'Sonans is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Fashion, and Merchandising.


  Sonans'' developer surface includes signup flow and 10 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.58
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.6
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
screenshot: https://apis.io/screenshots/sonans/sonans-2026-09-02T160159.png
security:
- kind: domain-security
  name: Sonans Domain Security
  slug: sonans-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sonans
tags:
- Company
- Artificial Intelligence
- AI Agents
- Fashion
- Merchandising
- Retail
- E-Commerce
website: https://sonans.ai
---
