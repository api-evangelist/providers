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
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: ScraperWatch provides a benchmarking API for web scrapers, exposing data about scraper performance and rankings.
  name: ScraperWatch API
  slug: scraperwatch-api
- description: 'ScraperWatch API as documented publicly: 14 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: ScraperWatch API
  slug: scraperwatch-com-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/scraperwatch-com/rules/scraperwatch-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scraperwatch-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scraperwatch-com/json-ld/scraperwatch-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scraperwatch-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/scraperwatch-com/vocabulary/scraperwatch-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scraperwatch-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scraperwatch-com/data-model/scraperwatch-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scraperwatch-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/scraperwatch-com/changelog/scraperwatch-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scraperwatch-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/scraperwatch-com/conformance/scraperwatch-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scraperwatch-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scraperwatch-com/llms/scraperwatch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scraperwatch-com-llms.txt
- group: other
  href: https://artifacts.apis.io/scraperwatch-com/hosts/scraperwatch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scraperwatch-com-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://scraperwatch.com/changelog/
- group: auth
  href: https://artifacts.apis.io/scraperwatch-com/security/scraperwatch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scraperwatch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scraperwatch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://scraperwatch.com/apis/
- group: company
  title: ''
  type: About
  url: https://scraperwatch.com/about/
- group: other
  title: ''
  type: ForProviders
  url: https://scraperwatch.com/for-providers/
coverage:
  checked: '2026-11-24'
  detail: Docs at https://scraperwatch.com/apis/ list API features but provide no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://scraperwatch.com/apis/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: ScraperWatch is an independent, data‑driven project that benchmarks and compares ready‑made web scrapers and scraping APIs across hundreds of websites. It aggregates public statistics, runs automated measurements, and publishes rankings, methodology, and raw data without sponsorship or paid influence. The service provides transparency on scraper reliability, performance, and pricing, and offers open data for developers and researchers.
json_schemas:
- name: GetResponse
  property_count: 5
  slug: scraperwatch-com-get-response
- name: GetV2ActsPndaGoogleSearchScraperRunSyncGetDatasetItemsRespon
  property_count: 14
  slug: scraperwatch-com-get-v2-acts-pnda-google-search-scraper-run-sync-get-dataset-items-respon
- name: PostRequest
  property_count: 2
  slug: scraperwatch-com-post-request
- name: PostResponse
  property_count: 5
  slug: scraperwatch-com-post-response
- name: PostV2ActsJohnvcGoogleMapsPlacesApiRunSyncGetDatasetItemsReq
  property_count: 2
  slug: scraperwatch-com-post-v2-acts-johnvc-google-maps-places-api-run-sync-get-dataset-items-req
- name: PostV2ActsPndaGoogleSearchScraperRunSyncGetDatasetItemsReque
  property_count: 3
  slug: scraperwatch-com-post-v2-acts-pnda-google-search-scraper-run-sync-get-dataset-items-reque
jsonld:
- class_count: 6
  name: Scraperwatch Com Context
  property_count: 23
  slug: scraperwatch-com-context
layout: provider
modified: '2026-11-23'
name: ScraperWatch
nav: Providers
network: true
overview: 'ScraperWatch is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Web Scraping, Benchmarks, Open Data, and API Comparison.


  The ScraperWatch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ScraperWatch''s developer surface includes changelog, documentation, and 12 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: ScraperWatch API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: scraperwatch-com-rules
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 19.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.48
  coverage:
    artifact_dirs: 16
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ScraperWatch Domain Security
  slug: scraperwatch-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scraperwatch-com
tags:
- Data
- Web Scraping
- Benchmarks
- Open Data
- API Comparison
website: https://scraperwatch.com/
---
