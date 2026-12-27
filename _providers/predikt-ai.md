---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    consent_identity: signal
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Partner-delivered, contact-sales data API that serves PREDIK''s enriched location-intelligence products - POI data, aggregated foot-traffic and mobility data, company and commercial-area intelligence, '
  name: PREDIK Location Intelligence & Foot Traffic Data API
  slug: predikt-ai-location-intelligence-data-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://predikdata.com/es/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://predikdata.com/es/feed/
- group: auth
  href: https://artifacts.apis.io/predikt-ai/security/predikt-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/predikt-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://predikdata.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/predik-data-driven-us/
- group: docs
  title: ''
  type: Documentation
  url: https://predikdata.com/location-intelligence-solutions/
- group: other
  title: ''
  type: Listing
  url: https://datarade.ai/data-providers/centralamericadata/profile
- group: commercial
  href: https://artifacts.apis.io/predikt-ai/plans/predikt-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/predikt-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/predikt-ai/rate-limits/predikt-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/predikt-ai-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/predikt-ai/llms/predikt-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/predikt-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/predikt-ai/well-known/predikt-ai-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/predikt-ai-robots.txt
- group: company
  title: ''
  type: Blog
  url: https://predikdata.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://predikdata.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://predikdata.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://predikdata.com/predik-data-driven-privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/predikt-ai/terms/predikt-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/predikt-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/predikt-ai/privacy/predikt-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/predikt-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/predikt-ai/eligibility/predikt-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/predikt-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/predikt-ai/ai-preferences/predikt-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/predikt-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/predikt-ai/data-license/predikt-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/predikt-ai-data-license.yml
coverage:
  checked: '2026-08-14'
  detail: PREDIK runs a real, live API - https://api.predikdata.com is an AWS API Gateway on its own domain whose /ping endpoint answers HTTP 200 "Healthy Connection" - but every other path returns 403 {"message":"Missing Authentication Token"}, and the provider's own llms.txt, a complete inventory of all ~200 pages on predikdata.com, lists no developer, documentation, API-reference or pricing page at all, so the contract is reachable only after a "Request a Demo" sales conversation.
  evidence:
  - status: 200
    url: https://api.predikdata.com/ping
  - status: 403
    url: https://api.predikdata.com/
  - status: 200
    url: https://predikdata.com/llms.txt
  - status: 404
    url: https://predikdata.com/.well-known/agent-card.json
  - status: 403
    url: https://predikdata.com/request_demo/
  reason: sales-gate
  state: gated
created: '2026-07-11'
description: PREDIK Data-Driven is a big-data analytics and location-intelligence research firm (founded 2008, Coral Gables, Florida) that builds enriched geospatial datasets for site selection, demand forecasting, and web/reference intelligence. Its products cover Point-of-Interest (POI) data, aggregated foot-traffic and human mobility data derived from anonymized mobile devices, company and commercial-area intelligence, and socio-demographic enrichment - divided into geohash-7 (150x150m) cells with 100-200+ variables and coverage of up to 96 countries. PREDIK is a data-delivery / contact-sales provider - datasets are licensed and delivered as managed feeds via REST API, SOAP API, Feed API, or S3 bucket in JSON, CSV, and SQL formats. There is no public self-serve developer API portal or published API reference; access is arranged directly with PREDIK or through the Datarade marketplace. Endpoints are not publicly documented and are therefore not modeled here.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/predikt-ai.png
layout: provider
modified: '2026-10-06'
name: PREDIK Data-Driven
nav: Providers
network: true
overview: 'PREDIK Data-Driven is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Web Intelligence, Data Enrichment, Company Data, B2B Data, and Sales Intelligence.


  PREDIK Data-Driven''s developer surface includes engineering blog, documentation, support, and 17 more developer resources.'
plans:
- name: PREDIK Data-Driven Plans Pricing
  plan_count: 0
  slug: predikt-ai-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: PREDIK Data-Driven Rate Limits
  slug: predikt-ai-rate-limits
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.14
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 16.1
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
screenshot: https://apis.io/screenshots/predikt-ai/predikt-ai-2026-09-02T151926.png
security:
- kind: domain-security
  name: PREDIK Data-Driven Domain Security
  slug: predikt-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: predikt-ai
tags:
- Web Intelligence
- Data Enrichment
- Company Data
- B2B Data
- Sales Intelligence
- Reference Data
- Location Intelligence
- Geospatial
- Foot Traffic
- POI
- Mobility Data
- Demand Forecasting
- Site Selection
- Alternative Data
website: https://predikdata.com/
---
