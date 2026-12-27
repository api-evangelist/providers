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
  type: Blog
  url: https://www.safegraph.com/blog/6-reasons-why-data-scientists-choose-safegraph-data/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.safegraph.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.safegraph.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.safegraph.com/docs/welcome
- group: company
  title: ''
  type: Blog
  url: https://www.safegraph.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.safegraph.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.safegraph.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.safegraph.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SafeGraphInc
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.safegraph.com/changelog/
- group: operate
  href: https://artifacts.apis.io/safegraph/changelog/safegraph-changelog.yml
  title: SafeGraph changelog (structured)
  type: ChangeLog
  url: changelog/safegraph-changelog.yml
- group: agent
  href: https://artifacts.apis.io/safegraph/llms/safegraph-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/safegraph-llms.txt
- group: build
  href: https://artifacts.apis.io/safegraph/packages/safegraph-packages.yml
  title: ''
  type: Packages
  url: packages/safegraph-packages.yml
- group: agent
  href: https://artifacts.apis.io/safegraph/well-known/safegraph-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/safegraph-well-known.yml
- group: auth
  href: https://artifacts.apis.io/safegraph/security/safegraph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safegraph-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/safegraph/terms/safegraph-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/safegraph-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/safegraph/privacy/safegraph-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/safegraph-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/safegraph/eligibility/safegraph-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/safegraph-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/safegraph/ai-preferences/safegraph-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/safegraph-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/safegraph/data-license/safegraph-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/safegraph-data-license.yml
created: '2026-07-17'
description: SafeGraph is a geospatial data company that builds and maintains high-quality Point of Interest (POI), building geometry, and geocoded address datasets used for location intelligence, site selection, competitive analysis, and machine-learning models. Its core products are Places (millions of POIs with base, rich, and premium attributes), Geometry (building-footprint polygons), Address (structured geocoded addresses across 25+ countries), and Spend (transaction data). Rather than a hosted REST API, SafeGraph delivers data as bulk parquet files via S3, Snowflake, AWS Data Exchange, CARTO, Databricks, and ArcGIS. Surfaced originally as a Sapphire Ventures portfolio company and enriched here from SafeGraph's public documentation, changelog, and packages.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/safegraph.png
layout: provider
modified: '2026-10-06'
name: SafeGraph
nav: Providers
network: true
overview: 'SafeGraph is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Analytics, Location Intelligence, Points of Interest, and Geospatial.


  SafeGraph''s developer surface includes engineering blog, documentation, pricing, changelog, and 16 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 17.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.5
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 16.5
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
screenshot: https://apis.io/screenshots/safegraph/safegraph-2026-09-02T154248.png
security:
- kind: domain-security
  name: SafeGraph Domain Security
  slug: safegraph-domain-security
  summary_line: TLSv1.3 · DMARC
slug: safegraph
tags:
- Company
- Data Analytics
- Location Intelligence
- Points of Interest
- Geospatial
- Geocoding
- Foot Traffic
- Data Delivery
website: https://www.safegraph.com/
---
