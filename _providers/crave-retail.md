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
  href: https://artifacts.apis.io/crave-retail/security/crave-retail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crave-retail-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/crave-retail/llms/crave-retail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crave-retail-llms.txt
- group: company
  title: ''
  type: Website
  url: https://craveretail.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://craveretail.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://craveretail.com/terms.html
- group: commercial
  href: https://artifacts.apis.io/crave-retail/terms/crave-retail-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crave-retail-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crave-retail/privacy/crave-retail-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crave-retail-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/crave-retail/ai-preferences/crave-retail-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crave-retail-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/crave-retail/data-license/crave-retail-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crave-retail-data-license.yml
created: '2026-07-17'
description: Crave Retail, Inc. builds in-store retail technology that connects shoppers, store associates, and product data across physical touchpoints. Its platform spans Crave Engage (customer-facing digital shopping assistants in fitting rooms, on the sales floor, and on mobile), Crave Assist (store-associate tools for floor visibility, service routing, and item lookup), and Smart Fitting Rooms, the RFID-based connected fitting-room product it started with. Crave reports 3,000+ live touchpoints, 27M+ shopper sessions, and operations across 10+ countries. The company is Techstars-backed. As of this enrichment pass it publishes a marketing and legal web presence but no public developer API, OpenAPI specification, SDKs, or documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crave-retail.png
layout: provider
modified: '2026-07-18'
name: Crave Retail
nav: Providers
network: true
overview: Crave Retail is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Retail Technology, In-Store, and Smart Fitting Rooms.
random_paper: 15
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.68
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.7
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
screenshot: https://apis.io/screenshots/crave-retail/crave-retail-2026-07-25T210649.png
security:
- kind: domain-security
  name: Crave Retail Domain Security
  slug: crave-retail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crave-retail
tags:
- Company
- Retail
- Retail Technology
- In-Store
- Smart Fitting Rooms
- RFID
- Shopping
- E-Commerce
website: https://craveretail.com/
---
