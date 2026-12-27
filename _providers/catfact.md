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
  band: agent-ready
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
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Cat Facts API Agentic Access
  operation_count: 3
  slug: catfact-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://catfact.ninja
  baseurl_source: spec
  conformant_ops: 1
  description: The Breeds API from Cat Facts API — 1 operation(s) for breeds.
  name: Cat Facts API Breeds API
  slug: catfact-breeds-api
- baseURL: https://catfact.ninja
  baseurl_source: spec
  conformant_ops: 1
  description: The Fact API from Cat Facts API — 1 operation(s) for fact.
  name: Cat Facts API Fact API
  slug: catfact-fact-api
- baseURL: https://catfact.ninja
  baseurl_source: spec
  conformant_ops: 1
  description: The Facts API from Cat Facts API — 1 operation(s) for facts.
  name: Cat Facts API Facts API
  slug: catfact-facts-api
artifact_total: 21
collections:
- collection_type: open
  name: Cat Facts Breeds API
  slug: open-catfact-breeds-api
- collection_type: open
  name: Cat Facts Breeds Fact API
  slug: open-catfact-fact-api
- collection_type: open
  name: Cat Breeds Facts API
  slug: open-catfact-facts-api
common:
- group: agent
  href: https://artifacts.apis.io/catfact/agentic-access/catfact-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/catfact-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/catfact/security/catfact-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/catfact-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://catfact.ninja/
- group: docs
  title: ''
  type: Documentation
  url: https://catfact.ninja/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/alexwohlbruck/cat-facts
- group: commercial
  href: https://artifacts.apis.io/catfact/plans/catfact-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/catfact-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/catfact/rate-limits/catfact-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/catfact-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/catfact/finops/catfact-finops.yml
  title: ''
  type: FinOps
  url: finops/catfact-finops.yml
created: '2026-06-13'
description: Free REST API providing random cat facts, breed information, and cat-related trivia for developers building fun applications and learning APIs. No authentication required; CORS enabled for frontend use. Endpoints return paginated JSON data with configurable limits and max-length filters.
examples:
- key_count: 12
  name: Breeds List Response
  slug: breeds-list-response
- key_count: 2
  name: Fact Response
  slug: fact-response
- key_count: 12
  name: Facts List Response
  slug: facts-list-response
finops:
- has_sources: false
  method: generated
  name: Cat Facts API Finops
  primary_unit: ''
  service_category: ''
  slug: catfact-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/catfact.png
json_schemas:
- name: BreedList
  property_count: 12
  slug: breed-list
- name: Breed
  property_count: 5
  slug: breed
- name: FactList
  property_count: 12
  slug: fact-list
- name: Fact
  property_count: 2
  slug: fact
jsonld:
- class_count: 2
  name: context Context
  property_count: 19
  slug: context
layout: provider
mcp_servers:
- description: Remote MCP server at catfact.ninja over HTTP; 3 tools listed.
  name: Cat Facts API MCP Server
  slug: catfact
modified: '2026-06-13'
name: Cat Facts API
nav: Providers
network: true
overview: 'Cat Facts API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Breeds API, Fact API, and Facts API. Tagged areas include Cat Facts, Trivia, Fun, Learning, and Free.


  The Cat Facts API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cat Facts API''s developer surface includes documentation and 7 more developer resources.'
plans:
- name: Cat Facts API Plans Pricing
  plan_count: 1
  slug: catfact-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Cat Facts API Rate Limits
  slug: catfact-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cat Facts API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: catfact-jsonschema-spectral-rules
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 25.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.13
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.3
    catalog_earned_first_party: 0.0
    catalog_gap: 69.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 60.1
    developer_ergonomics: 9.3
    discoverability: 60.0
    operational_transparency: 4.8
  previous_composite: 24.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/catfact/catfact-2026-06-20T174051.png
security:
- kind: domain-security
  name: Cat Facts API Domain Security
  slug: catfact-domain-security
  summary_line: TLSv1.3
slug: catfact
tags:
- Cat Facts
- Trivia
- Fun
- Learning
- Free
website: https://catfact.ninja/
---
