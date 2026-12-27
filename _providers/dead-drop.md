---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Dead Drop Agentic Access
  operation_count: 11
  slug: dead-drop-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.dead-drop.xyz/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Documentation API from Dead Drop — 2 operation(s) for documentation.
  name: Dead Drop Documentation API
  slug: dead-drop-documentation-api
- baseURL: https://api.dead-drop.xyz/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: Drop CRUD operations
  name: Dead Drop Drops API
  slug: dead-drop-drops-api
- baseURL: https://api.dead-drop.xyz/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Health check endpoints
  name: Dead Drop Health API
  slug: dead-drop-health-api
- baseURL: https://api.dead-drop.xyz/api/v1
  baseurl_source: declared
  description: Drop version history
  name: Dead Drop History API
  slug: dead-drop-history-api
artifact_total: 29
collections:
- collection_type: open
  name: dead-drop API v1 Documentation API
  slug: open-dead-drop-documentation-api
- collection_type: open
  name: dead-drop API v1 Documentation Drops API
  slug: open-dead-drop-drops-api
- collection_type: open
  name: dead-drop API v1 Documentation Health API
  slug: open-dead-drop-health-api
- collection_type: open
  name: dead-drop API v1 Documentation History API
  slug: open-dead-drop-history-api
- collection_type: open
  name: dead-drop API v1
  slug: open-dead-drop
common:
- group: commercial
  href: https://artifacts.apis.io/dead-drop/plans/dead-drop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dead-drop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dead-drop/rate-limits/dead-drop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dead-drop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dead-drop/finops/dead-drop-finops.yml
  title: ''
  type: FinOps
  url: finops/dead-drop-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://dead-drop.xyz/blog
- group: commercial
  title: MIT
  type: License
  url: https://github.com/davorinrusevljan/dead-drop/blob/main/LICENSE
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/davorinrusevljan/dead-drop/issues
- group: agent
  href: https://artifacts.apis.io/dead-drop/agentic-access/dead-drop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dead-drop-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dead-drop/security/dead-drop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dead-drop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dead-drop.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://davorinrusevljan.github.io/dead-drop/
- group: docs
  title: ''
  type: APIReference
  url: https://davorinrusevljan.github.io/dead-drop/latest/
- group: other
  title: ''
  type: APIsJSON
  url: https://davorinrusevljan.github.io/dead-drop/latest/openapi.json
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/davorinrusevljan/dead-drop
- group: commercial
  title: ''
  type: Legal
  url: https://github.com/davorinrusevljan/dead-drop/blob/main/LICENSE
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dead-drop.xyz/terms
- group: commercial
  href: https://artifacts.apis.io/dead-drop/terms/dead-drop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dead-drop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dead-drop/eligibility/dead-drop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dead-drop-eligibility.yml
created: '2026-05-16'
description: Privacy-focused, ephemeral data-sharing API with zero-knowledge encryption. Open source under MIT, built on Cloudflare Workers, Hono, and D1.
examples:
- key_count: 2
  name: Dead Drop Check Name Example
  slug: dead-drop-check-name-example
- key_count: 2
  name: Dead Drop Create Drop Example
  slug: dead-drop-create-drop-example
- key_count: 2
  name: Dead Drop Delete Drop Example
  slug: dead-drop-delete-drop-example
- key_count: 2
  name: Dead Drop Generate Name Example
  slug: dead-drop-generate-name-example
- key_count: 2
  name: Dead Drop Health Example
  slug: dead-drop-health-example
- key_count: 2
  name: Dead Drop List History Example
  slug: dead-drop-list-history-example
- key_count: 2
  name: Dead Drop Retrieve Drop Example
  slug: dead-drop-retrieve-drop-example
- key_count: 2
  name: Dead Drop Update Drop Example
  slug: dead-drop-update-drop-example
finops:
- has_sources: false
  method: generated
  name: Dead Drop Finops
  primary_unit: ''
  service_category: API
  slug: dead-drop-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dead-drop.png
json_schemas:
- name: Drop
  property_count: 13
  slug: dead-drop-drop
- name: Error
  property_count: 1
  slug: dead-drop-error
- name: Drop Version
  property_count: 4
  slug: dead-drop-version
json_structures:
- name: Dead Drop Drop Structure
  property_count: 13
  slug: dead-drop-drop-structure
jsonld:
- class_count: 18
  name: Dead Drop Context
  property_count: 2
  slug: dead-drop-context
layout: provider
modified: '2026-10-06'
name: Dead Drop
nav: Providers
network: true
overview: 'Dead Drop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Documentation API, Drops API, Health API, and 1 more. Tagged areas include Messaging, Privacy, Anonymous, and Open Source.


  The Dead Drop catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Dead Drop''s developer surface includes engineering blog, documentation, API reference, legal docs, and 13 more developer resources.'
plans:
- name: Dead Drop Plans Pricing
  plan_count: 1
  slug: dead-drop-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: Dead Drop Rate Limits
  slug: dead-drop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Dead Drop — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: dead-drop-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Dead Drop API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 4
  slug: dead-drop-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.39
  coverage:
    artifact_dirs: 19
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 61.0
    developer_ergonomics: 18.6
    discoverability: 42.9
    operational_transparency: 9.5
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dead-drop/dead-drop-2026-06-20T175740.png
security:
- kind: domain-security
  name: Dead Drop Domain Security
  slug: dead-drop-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dead-drop
tags:
- Messaging
- Privacy
- Anonymous
- Open Source
website: https://dead-drop.xyz
---
