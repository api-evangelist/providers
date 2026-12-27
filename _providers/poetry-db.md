---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Search and retrieve English-language poems by author, title, line content, and line count. Returns structured JSON with title, author, lines array, and linecount fields. No authentication required.
  name: PoetryDB API
  slug: poetry-db
artifact_total: 12
common:
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/thundercomb/poetrydb/issues
- group: commercial
  title: GPL-2.0
  type: License
  url: https://github.com/thundercomb/poetrydb/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/poetry-db/security/poetry-db-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/poetry-db-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/poetry-db/security/poetry-db-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poetry-db-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://poetrydb.org
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/thundercomb/poetrydb/blob/master/README.md
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/thundercomb
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/thundercomb/poetrydb
- group: other
  title: ''
  type: X
  url: https://x.com/po3db
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/poetry-db/refs/heads/main/plans/poetry-db-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/poetry-db/refs/heads/main/rate-limits/poetry-db-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/poetry-db/refs/heads/main/finops/poetry-db-finops.yml
created: '2026-06-13'
description: PoetryDB is a public REST API providing programmatic access to a database of English-language poems. Developers can search the collection by author name, poem title, line content, and line count. The API requires no authentication or API key, returns JSON or plain text responses, and supports CORS. It is built on Ruby and Sinatra with a MongoDB datastore and is maintained as a free open-source resource for poets and developers.
examples:
- key_count: 4
  name: Get Poems By Author
  slug: get-poems-by-author
- key_count: 4
  name: Get Poems By Linecount
  slug: get-poems-by-linecount
- key_count: 4
  name: Get Random Poems
  slug: get-random-poems
finops:
- has_sources: false
  method: generated
  name: PoetryDB Finops
  primary_unit: ''
  service_category: ''
  slug: poetry-db-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/poetry-db.png
json_schemas:
- name: Poem
  property_count: 4
  slug: poem
jsonld:
- class_count: 5
  name: context Context
  property_count: 1
  slug: context
layout: provider
modified: '2026-06-13'
name: PoetryDB
nav: Providers
network: true
overview: 'PoetryDB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Poetry, Literature, Public Domain, English Language, and Search.


  The PoetryDB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PoetryDB''s developer surface includes documentation and 12 more developer resources.'
plans:
- name: PoetryDB Plans Pricing
  plan_count: 1
  slug: poetry-db-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: PoetryDB Rate Limits
  slug: poetry-db-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: PoetryDB — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: poetry-db-jsonschema-spectral-rules
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 13.3
      score: 15.7
      weight: 0.15
    - against: base
      contribution: -2.36
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 23.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.57
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.3
    catalog_earned_first_party: 0.0
    catalog_gap: 69.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 48.4
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 14.3
  open_source:
    applies: true
    score: 0.0
  previous_composite: 21.6
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/poetry-db/poetry-db-2026-06-20T191838.png
security:
- kind: domain-security
  name: PoetryDB Domain Security
  slug: poetry-db-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: PoetryDB Vulnerability Disclosure
  slug: poetry-db-vulnerability-disclosure
  summary_line: no policy recorded
slug: poetry-db
tags:
- Poetry
- Literature
- Public Domain
- English Language
- Search
- Open Data
website: https://poetrydb.org
---
