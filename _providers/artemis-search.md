---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 24.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.search-artemis.com
  baseurl_source: declared
  description: 'The Artemis Search API runs a search over a project''s dataset: POST /search takes a project ID, a natural-language search query, a number of synthetic-data batches, a topK and an optional Pandas filte'
  name: Artemis Search API
  slug: artemis-search-api
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/artemis-search/rate-limits/artemis-search-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/artemis-search-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/artemis-search/plans/artemis-search-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/artemis-search-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/artemis-search/rules/artemis-search-rules.yml
  title: ''
  type: Spectral
  url: rules/artemis-search-rules.yml
- group: design
  href: https://artifacts.apis.io/artemis-search/json-ld/artemis-search-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/artemis-search-context.jsonld
- group: design
  href: https://artifacts.apis.io/artemis-search/vocabulary/artemis-search-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/artemis-search-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/artemis-search/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/artemis-search/data-model/artemis-search-data-model.yml
  title: ''
  type: DataModel
  url: data-model/artemis-search-data-model.yml
- group: design
  href: https://artifacts.apis.io/artemis-search/conventions/artemis-search-conventions.yml
  title: ''
  type: Conventions
  url: conventions/artemis-search-conventions.yml
- group: auth
  href: https://artifacts.apis.io/artemis-search/authentication/artemis-search-authentication.yml
  title: ''
  type: Authentication
  url: authentication/artemis-search-authentication.yml
- group: design
  href: https://artifacts.apis.io/artemis-search/errors/artemis-search-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/artemis-search-error-codes.yml
- group: design
  href: https://artifacts.apis.io/artemis-search/conformance/artemis-search-conformance.yml
  title: ''
  type: Conformance
  url: conformance/artemis-search-conformance.yml
- group: other
  href: https://artifacts.apis.io/artemis-search/overlays/artemis-search-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/artemis-search-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/artemis-search/llms/artemis-search-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/artemis-search-llms.txt
- group: other
  href: https://artifacts.apis.io/artemis-search/a2a/artemis-search-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/artemis-search-a2a.yml
- group: other
  href: https://artifacts.apis.io/artemis-search/hosts/artemis-search-hosts.yml
  title: ''
  type: Hosts
  url: hosts/artemis-search-hosts.yml
- group: other
  href: https://artifacts.apis.io/artemis-search/vendors/artemis-search-vendors.yml
  title: ''
  type: Vendors
  url: vendors/artemis-search-vendors.yml
- group: auth
  href: https://artifacts.apis.io/artemis-search/security/artemis-search-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artemis-search-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://search-artemis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.search-artemis.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.search-artemis.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.search-artemis.com/get-started/quickstart
- group: start
  title: ''
  type: Login
  url: https://app.search-artemis.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/search-artemis/
created: '2026-12-09'
description: Artemis Search (Artemis Labs Inc., backed by Y Combinator) builds AI-powered research agents for B2B prospecting; its website now pitches finding decision makers on LinkedIn Sales Navigator. Its public documentation describes the Artemis Search platform of projects, datasets and machines, and a Bearer-authenticated REST endpoint, POST /search, that runs an intelligent search over an uploaded dataset and returns ranked, labelled matches with match probabilities.
json_schemas:
- name: PostSearchResponse
  property_count: 3
  slug: artemis-search-post-search-response
jsonld:
- class_count: 1
  name: Artemis Search Context
  property_count: 3
  slug: artemis-search-context
layout: provider
modified: '2026-12-09'
name: Artemis Search
nav: Providers
network: true
overview: 'Artemis Search is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Search, Artificial Intelligence, Sales Prospecting, and Lead Generation.


  The Artemis Search catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Artemis Search''s developer surface includes authentication, documentation, API reference, getting-started guide, and 19 more developer resources.'
plans:
- name: Artemis Search Plans Pricing
  plan_count: 1
  slug: artemis-search-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Artemis Search Rate Limits
  slug: artemis-search-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Artemis Search API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: artemis-search-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    base: 31.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.69
  coverage:
    artifact_dirs: 24
    catalog_earned: 67.2
    catalog_earned_first_party: 16.0
    catalog_gap: 47.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 41.3
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 30.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Artemis Search Authentication
  slug: artemis-search-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Artemis Search Domain Security
  slug: artemis-search-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: artemis-search-run-search
  slug: artemis-search-run-search
  url: https://artifacts.apis.io/artemis-search/skills/artemis-search-run-search.md
slug: artemis-search
tags:
- Company
- Search
- Artificial Intelligence
- Sales Prospecting
- Lead Generation
- Semantic Search
website: https://search-artemis.com/
---
