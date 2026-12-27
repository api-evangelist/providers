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
    mcp_server: verified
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://dailymealz.com
- group: company
  title: ''
  type: Blog
  url: https://dailymealz.com/blog/
- group: operate
  title: ''
  type: Support
  url: http://help.dailymealz.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dailymealz.com/terms
- group: auth
  href: https://artifacts.apis.io/dailymealz/security/dailymealz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dailymealz-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/dailymealz/terms/dailymealz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dailymealz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dailymealz/eligibility/dailymealz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dailymealz-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dailymealz/ai-preferences/dailymealz-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dailymealz-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dailymealz/data-license/dailymealz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dailymealz-data-license.yml
created: '2026-07-17'
description: DailyMealz is a Saudi Arabia-based meal subscription service that delivers fresh daily lunches and full-day meal plans sourced from a network of more than sixty partner restaurants. Subscribers choose a package (healthy, keto, diet, and similar options), select meals from a rotating menu, and control delivery timing through the DailyMealz mobile app. The company also operates a DailyMealz for Business offering for corporate meal programs. It was surfaced as a portfolio company of 500 Global and added to the API Evangelist network for enrichment; DailyMealz is an app-first consumer brand and publishes no public developer API surface, documentation portal, or API specifications as of this profiling round.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dailymealz.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.dailymealz.com over HTTP.
  name: DailyMealz MCP Server
  slug: dailymealz
modified: '2026-07-18'
name: DailyMealz
nav: Providers
network: true
overview: 'DailyMealz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Delivery, Meal Subscription, Food and Beverage, and Saudi Arabia.


  DailyMealz''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 10.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.85
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 8.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dailymealz/dailymealz-2026-07-25T211139.png
security:
- kind: domain-security
  name: DailyMealz Domain Security
  slug: dailymealz-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dailymealz
tags:
- Company
- Food Delivery
- Meal Subscription
- Food and Beverage
- Saudi Arabia
- Subscription
- Food Tech
website: https://dailymealz.com
---
