---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Breaking Bad Agentic Access
  operation_count: 11
  slug: breaking-bad-agentic-access
  summary_line: 11 operations
api_count: 4
apis:
- baseURL: https://www.breakingbadapi.com/api
  baseurl_source: declared
  description: Characters from the Breaking Bad and Better Call Saul universe.
  name: Breaking Bad Characters API
  slug: breaking-bad-characters-api
- baseURL: https://www.breakingbadapi.com/api
  baseurl_source: declared
  description: On-screen deaths catalogued across the series.
  name: Breaking Bad Deaths API
  slug: breaking-bad-deaths-api
- baseURL: https://www.breakingbadapi.com/api
  baseurl_source: declared
  description: Episodes from the Breaking Bad and Better Call Saul series.
  name: Breaking Bad Episodes API
  slug: breaking-bad-episodes-api
- baseURL: https://www.breakingbadapi.com/api
  baseurl_source: declared
  description: Memorable quotes attributed to characters.
  name: Breaking Bad Quotes API
  slug: breaking-bad-quotes-api
artifact_total: 22
collections:
- collection_type: open
  name: Breaking Bad Characters API
  slug: open-breaking-bad-characters-api
- collection_type: open
  name: Breaking Bad Characters Deaths API
  slug: open-breaking-bad-deaths-api
- collection_type: open
  name: Breaking Bad Characters Episodes API
  slug: open-breaking-bad-episodes-api
- collection_type: open
  name: Breaking Bad Characters Quotes API
  slug: open-breaking-bad-quotes-api
- collection_type: open
  name: Breaking Bad API
  slug: open-breaking-bad
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/timbiles/Breaking-Bad--API/issues
- group: agent
  href: https://artifacts.apis.io/breaking-bad/agentic-access/breaking-bad-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/breaking-bad-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/timbiles/Breaking-Bad--API
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/timbiles/Breaking-Bad--API
- group: commercial
  title: ''
  type: License
  url: https://github.com/timbiles/Breaking-Bad--API/blob/master/LICENSE.rst
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: commercial
  title: Free / Anonymous
  type: Plans
  url: https://github.com/timbiles/Breaking-Bad--API#readme
- group: operate
  title: 10,000 Requests Per Day
  type: RateLimits
  url: https://github.com/timbiles/Breaking-Bad--API#readme
- group: design
  href: https://artifacts.apis.io/breaking-bad/json-ld/breaking-bad-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/breaking-bad-context.jsonld
- group: design
  href: https://artifacts.apis.io/breaking-bad/vocabulary/breaking-bad-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/breaking-bad-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/breaking-bad/rules/breaking-bad-rules.yml
  title: ''
  type: SpectralRules
  url: rules/breaking-bad-rules.yml
- group: commercial
  href: https://artifacts.apis.io/breaking-bad/terms/breaking-bad-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/breaking-bad-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/breaking-bad/data-license/breaking-bad-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/breaking-bad-data-license.yml
created: '2026-05-28'
description: Community-built REST API exposing characters, quotes, episodes, and on-screen deaths from the Breaking Bad and Better Call Saul television universe. The original hosted service at breakingbadapi.com is no longer reachable as of 2026-05-29 (DNS does not resolve). The canonical source code remains at github.com/timbiles/Breaking-Bad--API under BSD-3-Clause and is the basis for the historical OpenAPI and capability artifacts in this repo.
examples:
- key_count: 8
  name: Breaking Bad Getrandomdeath Example
  slug: breaking-bad-getrandomdeath-example
image: https://github.com/timbiles/Breaking-Bad--API/raw/master/public/favicon.ico
json_schemas:
- name: Character
  property_count: 11
  slug: breaking-bad-character
- name: Death
  property_count: 8
  slug: breaking-bad-death
- name: Episode
  property_count: 7
  slug: breaking-bad-episode
- name: Quote
  property_count: 4
  slug: breaking-bad-quote
json_structures:
- name: Breaking Bad Character Structure
  property_count: 11
  slug: breaking-bad-character-structure
- name: Breaking Bad Death Structure
  property_count: 8
  slug: breaking-bad-death-structure
- name: Breaking Bad Episode Structure
  property_count: 7
  slug: breaking-bad-episode-structure
- name: Breaking Bad Quote Structure
  property_count: 4
  slug: breaking-bad-quote-structure
jsonld:
- class_count: 4
  name: Breaking Bad Context
  property_count: 27
  slug: breaking-bad-context
layout: provider
modified: '2026-05-29'
name: Breaking Bad
nav: Providers
network: true
overview: 'Breaking Bad is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Characters API, Deaths API, Episodes API, and 1 more. Tagged areas include Video, Television, Public APIs, Open Source, and Breaking Bad.


  The Breaking Bad catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Breaking Bad — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: breaking-bad-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Breaking Bad API Rules
  rule_count: 32
  severity_counts:
    error: 10
    hint: 0
    info: 9
    warn: 13
  slug: breaking-bad-rules
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 21.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.44
  coverage:
    artifact_dirs: 14
    catalog_earned: 62.4
    catalog_earned_first_party: 0.0
    catalog_gap: 52.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 28.3
    developer_ergonomics: 9.3
    discoverability: 78.6
    operational_transparency: 4.8
  previous_composite: 20.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 5
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/breaking-bad/breaking-bad-2026-06-20T173647.png
slug: breaking-bad
tags:
- Video
- Television
- Public APIs
- Open Source
- Breaking Bad
- Better Call Saul
- Pop Culture
- Deprecated
---
