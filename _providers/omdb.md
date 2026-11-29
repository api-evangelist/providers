---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OMDb Agentic Access
  operation_count: 3
  slug: omdb-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Dedicated image endpoint returning high-resolution movie and TV show poster art (up to 2000×3000 px) for over 280,000 titles, updated daily. Access is restricted to Patreon patrons.
  name: OMDb Poster API
  slug: omdb-poster-api
- baseURL: https://www.omdbapi.com
  baseurl_source: spec
  description: The ID Parameter API from OMDb — 1 operation(s) for id parameter.
  name: OMDb ID Parameter API
  slug: omdb-id-parameter-api
- baseURL: https://www.omdbapi.com
  baseurl_source: spec
  description: The Search Parameter API from OMDb — 1 operation(s) for search parameter.
  name: OMDb Search Parameter API
  slug: omdb-search-parameter-api
- baseURL: https://www.omdbapi.com
  baseurl_source: spec
  description: The Title Parameter API from OMDb — 1 operation(s) for title parameter.
  name: OMDb Title Parameter API
  slug: omdb-title-parameter-api
artifact_total: 20
collections:
- collection_type: open
  name: OMDb ID Parameter API
  slug: open-omdb-id-parameter-api
- collection_type: open
  name: OMDb ID Parameter Search Parameter API
  slug: open-omdb-search-parameter-api
- collection_type: open
  name: OMDb ID Parameter Title Parameter API
  slug: open-omdb-title-parameter-api
common:
- group: agent
  href: https://artifacts.apis.io/omdb/agentic-access/omdb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/omdb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/omdb/security/omdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omdb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/omdb/authentication/omdb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/omdb-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.omdbapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.omdbapi.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/omdbapi/OMDb-API
- group: commercial
  title: ''
  type: Pricing
  url: https://www.omdbapi.com/apikey.aspx
- group: commercial
  href: https://artifacts.apis.io/omdb/plans/omdb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/omdb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/omdb/rate-limits/omdb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/omdb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/omdb/finops/omdb-finops.yml
  title: ''
  type: FinOps
  url: finops/omdb-finops.yml
- group: start
  title: ''
  type: Signup
  url: https://www.omdbapi.com/apikey.aspx
- group: other
  title: ''
  type: Patreon
  url: https://www.patreon.com/omdb
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/omdb/refs/heads/main/vocabulary/omdb-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/omdb/refs/heads/main/json-ld/omdb-context.jsonld
created: '2026-06-12'
description: Open Movie Database REST API providing movie and TV show metadata, ratings, poster images, and episode data from a community-maintained database. Supports lookup by IMDb ID or title, full-text search, and a dedicated Poster API for high-resolution cover art available to patrons.
examples:
- key_count: 2
  name: OMDb Error Response
  slug: omdb-error-response
- key_count: 3
  name: OMDb Search Results
  slug: omdb-search-results
- key_count: 25
  name: OMDb Title By Id
  slug: omdb-title-by-id
finops:
- has_sources: false
  method: generated
  name: OMDb Finops
  primary_unit: ''
  service_category: ''
  slug: omdb-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/omdb.png
json_schemas:
- name: OMDb Search Result
  property_count: 4
  slug: omdb-search-result
- name: OMDb Title Result
  property_count: 26
  slug: omdb-title-result
jsonld:
- class_count: 3
  name: Omdb Context
  property_count: 30
  slug: omdb-context
layout: provider
modified: '2026-06-12'
name: OMDb
nav: Providers
network: true
overview: 'OMDb publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including ID Parameter API, Search Parameter API, Title Parameter API, and 1 more. Tagged areas include Movies, Television, Entertainment, Metadata, and Ratings.


  The OMDb catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OMDb''s developer surface includes authentication, documentation, GitHub presence, pricing, signup flow, and 9 more developer resources.'
plans:
- name: OMDb Plans Pricing
  plan_count: 2
  slug: omdb-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: OMDb Rate Limits
  slug: omdb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OMDb — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: omdb-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 13.3
      score: 10.8
      weight: 0.15
    base: 36.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.64
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 23.5
    contract_quality: 67.9
    developer_ergonomics: 21.4
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 35.6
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
    score: 10.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/omdb/omdb-2026-06-20T190703.png
security:
- kind: authentication
  name: OMDb Authentication
  slug: omdb-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OMDb Domain Security
  slug: omdb-domain-security
  summary_line: TLSv1.3 · DMARC
slug: omdb
tags:
- Movies
- Television
- Entertainment
- Metadata
- Ratings
- Posters
- IMDb
- Open Data
website: https://www.omdbapi.com/
---
