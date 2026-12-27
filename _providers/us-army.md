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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: US Army Agentic Access
  operation_count: 4
  slug: us-army-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: The US Army provides open data resources through data.gov and maintains open source projects through the US Army Research Laboratory GitHub organization. Army data includes geospatial datasets, resear
  name: US Army Open Data
  slug: us-army-open-data
- baseURL: https://api.army.mil/api/v1
  baseurl_source: declared
  description: The Articles API from US Army — 2 operation(s) for articles.
  name: US Army Articles API
  slug: us-army-articles-api
- baseURL: https://api.army.mil/api/v1
  baseurl_source: declared
  description: The Events API from US Army — 1 operation(s) for events.
  name: US Army Events API
  slug: us-army-events-api
- baseURL: https://api.army.mil/api/v1
  baseurl_source: declared
  description: The News API from US Army — 1 operation(s) for news.
  name: US Army News API
  slug: us-army-news-api
artifact_total: 19
collections:
- collection_type: open
  name: US Army Public Articles API
  slug: open-us-army-articles-api
- collection_type: open
  name: US Army Public Articles Events API
  slug: open-us-army-events-api
- collection_type: open
  name: US Army Public Articles News API
  slug: open-us-army-news-api
- collection_type: open
  name: US Army Public API
  slug: open-us-army-public
common:
- group: commercial
  href: https://artifacts.apis.io/us-army/plans/us-army-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/us-army-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/us-army/rate-limits/us-army-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/us-army-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/us-army/finops/us-army-finops.yml
  title: ''
  type: FinOps
  url: finops/us-army-finops.yml
- group: agent
  href: https://artifacts.apis.io/us-army/agentic-access/us-army-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/us-army-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/us-army/security/us-army-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-army-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/us-army
created: '2024-11-21'
description: The US Army is the largest branch of the United States military and is responsible for conducting ground combat operations. Its mission is to defend the nation and support humanitarian, peacekeeping, and training missions worldwide. The Army maintains a public API at api.army.mil providing access to news articles, events, and official content using OpenAPI 3 specification.
examples:
- key_count: 2
  name: US Army Public Get Article By Id Example
  slug: us-army-public-get-article-by-id-example
finops:
- has_sources: false
  method: generated
  name: US Army Finops
  primary_unit: request
  service_category: API
  slug: us-army-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/us-army.png
json_schemas:
- name: US Army Article
  property_count: 11
  slug: us-army-article
json_structures:
- name: US Army Article Structure
  property_count: 0
  slug: us-army-article-structure
jsonld:
- class_count: 20
  name: Us Army Context
  property_count: 7
  slug: us-army-context
layout: provider
modified: '2026-05-19'
name: US Army
nav: Providers
network: true
overview: 'US Army publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Articles API, Events API, News API, and 1 more. Tagged areas include Army, Federal Government, Military, Defense, and Open Data.


  The US Army catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.'
plans:
- name: US Army Plans Pricing
  plan_count: 3
  slug: us-army-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: US Army Rate Limits
  slug: us-army-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: US Army — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: us-army-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: US Army — public rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 4
  slug: us-army-public-rules
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 26.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.76
  coverage:
    artifact_dirs: 17
    catalog_earned: 55.9
    catalog_earned_first_party: 0.0
    catalog_gap: 59.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 58.1
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/us-army/us-army-2026-06-20T200556.png
security:
- kind: domain-security
  name: US Army Domain Security
  slug: us-army-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: us-army
tags:
- Army
- Federal Government
- Military
- Defense
- Open Data
- News
---
