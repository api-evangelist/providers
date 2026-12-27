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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 23.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: jService Agentic Access
  operation_count: 6
  slug: jservice-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: http://jservice.io
  baseurl_source: declared
  description: Category collections of clues.
  name: jService Categories API
  slug: jservice-categories-api
- baseURL: http://jservice.io
  baseurl_source: declared
  description: Jeopardy! questions, answers, and metadata.
  name: jService Clues API
  slug: jservice-clues-api
- baseURL: http://jservice.io
  baseurl_source: declared
  description: User-driven reporting of invalid clues.
  name: jService Moderation API
  slug: jservice-moderation-api
artifact_total: 22
collections:
- collection_type: open
  name: jService Trivia Categories API
  slug: open-jservice-categories-api
- collection_type: open
  name: jService Trivia Categories Clues API
  slug: open-jservice-clues-api
- collection_type: open
  name: jService Trivia Categories Moderation API
  slug: open-jservice-moderation-api
- collection_type: open
  name: jService Trivia API
  slug: open-jservice
common:
- group: design
  href: https://artifacts.apis.io/jservice/rules/jservice-rules.yml
  title: ''
  type: Spectral
  url: rules/jservice-rules.yml
- group: design
  href: https://artifacts.apis.io/jservice/rules/jservice-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/jservice-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/jservice/data-model/jservice-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jservice-data-model.yml
- group: design
  href: https://artifacts.apis.io/jservice/errors/jservice-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jservice-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jservice/conformance/jservice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jservice-conformance.yml
- group: other
  href: https://artifacts.apis.io/jservice/hosts/jservice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jservice-hosts.yml
- group: other
  href: https://artifacts.apis.io/jservice/vendors/jservice-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jservice-vendors.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/sottenad/jService/issues
- group: agent
  href: https://artifacts.apis.io/jservice/agentic-access/jservice-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jservice-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jservice/security/jservice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jservice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/sottenad/jService
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/sottenad/jService
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: other
  title: ''
  type: DataSource
  url: https://j-archive.com
coverage:
  checked: '2026-12-09'
  detail: The original hosted endpoint at jservice.io returns HTTP 410 Gone for all API and spec paths, and no documentation host is available.
  evidence:
  - status: 410
    url: http://jservice.io/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-05-28'
description: jService is an open source Ruby on Rails trivia API that serves approximately 200,000 Jeopardy! questions, answers, and categories scraped from the J! Archive fan site. The original public deployment at jservice.io is no longer operational, but the project (sottenad/jService, MIT licensed) remains available for self-hosting against PostgreSQL. The API exposes random clues, final Jeopardy clues, filtered clue queries, category listings, single-category lookup, and invalid-clue reporting under /api/*.
examples:
- key_count: 4
  name: jService Categories Example
  slug: jservice-categories-example
- key_count: 4
  name: jService Category Example
  slug: jservice-category-example
- key_count: 4
  name: jService Clues Example
  slug: jservice-clues-example
- key_count: 4
  name: jService Final Example
  slug: jservice-final-example
- key_count: 4
  name: jService Invalid Example
  slug: jservice-invalid-example
- key_count: 4
  name: jService Random Example
  slug: jservice-random-example
image: https://avatars.githubusercontent.com/u/957383?v=4
json_schemas:
- name: jService Category
  property_count: 6
  slug: jservice-category
- name: jService Clue
  property_count: 9
  slug: jservice-clue
json_structures:
- name: jService Category Structure
  property_count: 5
  slug: jservice-category-structure
- name: jService Clue Structure
  property_count: 8
  slug: jservice-clue-structure
jsonld:
- class_count: 4
  name: Jservice Context
  property_count: 12
  slug: jservice-context
layout: provider
modified: '2026-05-30'
name: jService
nav: Providers
network: true
overview: 'jService publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Categories API, Clues API, and Moderation API. Tagged areas include Trivia, Jeopardy, Open Source, Ruby, and Ruby on Rails.


  The jService catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: jService — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: jservice-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: jService API Rules
  rule_count: 11
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 5
  slug: jservice-rules
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: base
      contribution: -1.98
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 19.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.75
  coverage:
    artifact_dirs: 23
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 31.8
    contract_quality: 15.6
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 16.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jservice/jservice-2026-06-20T183813.png
security:
- kind: domain-security
  name: jService Domain Security
  slug: jservice-domain-security
  summary_line: TLSv1.3
slug: jservice
tags:
- Trivia
- Jeopardy
- Open Source
- Ruby
- Ruby on Rails
- Public APIs
---
