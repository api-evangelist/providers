---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    openapi_examples: documented
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Open Movie Database Agentic Access
  operation_count: 2
  slug: the-open-movie-database-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://img.omdbapi.com
  baseurl_source: declared
  description: Retrieve movie, series, and episode details by ID or title.
  name: The Open Movie Database Movies API
  slug: the-open-movie-database-movies-api
- baseURL: https://img.omdbapi.com
  baseurl_source: declared
  description: Search for movies and series by title.
  name: The Open Movie Database Search API
  slug: the-open-movie-database-search-api
artifact_total: 17
collections:
- collection_type: open
  name: The Open Movie Database Movies API
  slug: open-the-open-movie-database-movies-api
- collection_type: open
  name: The Open Movie Database Movies Search API
  slug: open-the-open-movie-database-search-api
- collection_type: open
  name: The Open Movie Database API
  slug: open-the-open-movie-database
common:
- group: other
  href: https://artifacts.apis.io/the-open-movie-database/capabilities/the-open-movie-database-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/the-open-movie-database-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/the-open-movie-database/plans/the-open-movie-database-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-open-movie-database-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/the-open-movie-database/rate-limits/the-open-movie-database-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-open-movie-database-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/the-open-movie-database/finops/the-open-movie-database-finops.yml
  title: ''
  type: FinOps
  url: finops/the-open-movie-database-finops.yml
- group: agent
  href: https://artifacts.apis.io/the-open-movie-database/agentic-access/the-open-movie-database-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-open-movie-database-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/the-open-movie-database/security/the-open-movie-database-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-open-movie-database-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/the-open-movie-database/authentication/the-open-movie-database-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-open-movie-database-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/omdbapi
- group: company
  title: ''
  type: Website
  url: https://www.omdbapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.omdbapi.com/
- group: start
  title: ''
  type: Signup
  url: https://www.omdbapi.com/apikey.aspx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.omdbapi.com/legal.htm
- group: company
  title: ''
  type: Website
  url: http://www.omdbapi.com/
- group: commercial
  href: https://artifacts.apis.io/the-open-movie-database/terms/the-open-movie-database-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-open-movie-database-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-open-movie-database/eligibility/the-open-movie-database-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-open-movie-database-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/the-open-movie-database/ai-preferences/the-open-movie-database-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/the-open-movie-database-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/the-open-movie-database/data-license/the-open-movie-database-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/the-open-movie-database-data-license.yml
created: '2025-03-01'
description: The OMDb API is a RESTful web service to obtain movie, series, and episode information. All content and images on the site are contributed and maintained by users. Access movie and TV metadata including title, year, genre, director, cast, plot, ratings, and IMDb data. Search by title or look up by IMDb ID. Requires a free API key obtained at omdbapi.com/apikey.aspx.
examples:
- key_count: 2
  name: The Open Movie Database Get Movie Example
  slug: the-open-movie-database-get-movie-example
finops:
- has_sources: false
  method: generated
  name: The Open Movie Database Finops
  primary_unit: request
  service_category: API
  slug: the-open-movie-database-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-open-movie-database.png
json_schemas:
- name: OMDb Movie
  property_count: 29
  slug: the-open-movie-database-movie
json_structures:
- name: The Open Movie Database Movie Structure
  property_count: 0
  slug: the-open-movie-database-movie-structure
jsonld:
- class_count: 30
  name: The Open Movie Database Context
  property_count: 7
  slug: the-open-movie-database-context
layout: provider
modified: '2026-05-19'
name: The Open Movie Database
nav: Providers
network: true
overview: 'The Open Movie Database publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Movies API and Search API. Tagged areas include Entertainment, Movies, Television, IMDb, and Metadata.


  The The Open Movie Database catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  The Open Movie Database''s developer surface includes authentication, documentation, signup flow, and 14 more developer resources.'
plans:
- name: The Open Movie Database Plans Pricing
  plan_count: 3
  slug: the-open-movie-database-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: The Open Movie Database Rate Limits
  slug: the-open-movie-database-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: The Open Movie Database — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: the-open-movie-database-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 9
  extends: []
  name: The Open Movie Database API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 3
  slug: the-open-movie-database-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 39.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.24
  coverage:
    artifact_dirs: 22
    catalog_earned: 64.2
    catalog_earned_first_party: 0.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 23.5
    contract_quality: 67.2
    developer_ergonomics: 21.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/the-open-movie-database/the-open-movie-database-2026-06-20T195233.png
security:
- kind: authentication
  name: The Open Movie Database Authentication
  slug: the-open-movie-database-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: The Open Movie Database Domain Security
  slug: the-open-movie-database-domain-security
  summary_line: TLSv1.3 · DMARC
slug: the-open-movie-database
tags:
- Entertainment
- Movies
- Television
- IMDb
- Metadata
- Video
- Public APIs
website: https://www.omdbapi.com/
---
