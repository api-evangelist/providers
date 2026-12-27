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
    auth_clarity: false
    cli: quarter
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: kanye.rest Agentic Access
  operation_count: 3
  slug: kanye-rest-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.kanye.rest
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints that return random or bulk Kanye West quotes.
  name: kanye.rest Quotes API
  slug: kanye-rest-quotes-api
artifact_total: 14
collections:
- collection_type: open
  name: Kanye REST Quotes API
  slug: open-kanye-rest-quotes-api
- collection_type: open
  name: Kanye REST
  slug: open-kanye-rest
common:
- group: company
  title: ''
  type: Blog
  url: https://kanye.rest/blog/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ajzbc/kanye.rest/issues
- group: agent
  href: https://artifacts.apis.io/kanye-rest/agentic-access/kanye-rest-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kanye-rest-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kanye-rest/security/kanye-rest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kanye-rest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kanye.rest
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ajzbc/kanye.rest
- group: commercial
  title: MIT License
  type: License
  url: https://github.com/ajzbc/kanye.rest/blob/master/LICENSE
- group: build
  title: kanye.rest-cli (archived)
  type: CLI
  url: https://github.com/ajzbc/kanye.rest-cli
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: design
  href: https://artifacts.apis.io/kanye-rest/rules/kanye-rest-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/kanye-rest-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/kanye-rest/vocabulary/kanye-rest-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kanye-rest-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kanye-rest/json-ld/kanye-rest-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kanye-rest-context.jsonld
- group: docs
  href: https://artifacts.apis.io/kanye-rest/json-schema/kanye-rest-quote-schema.json
  title: Quote
  type: JSONSchema
  url: json-schema/kanye-rest-quote-schema.json
- group: docs
  href: https://artifacts.apis.io/kanye-rest/json-schema/kanye-rest-quote-list-schema.json
  title: QuoteList
  type: JSONSchema
  url: json-schema/kanye-rest-quote-list-schema.json
- group: design
  href: https://artifacts.apis.io/kanye-rest/json-structure/kanye-rest-quote-structure.json
  title: Quote
  type: JSONStructure
  url: json-structure/kanye-rest-quote-structure.json
- group: design
  href: https://artifacts.apis.io/kanye-rest/json-structure/kanye-rest-quote-list-structure.json
  title: QuoteList
  type: JSONStructure
  url: json-structure/kanye-rest-quote-list-structure.json
- group: build
  href: https://artifacts.apis.io/kanye-rest/examples/kanye-rest-quote-example.json
  title: Quote Example
  type: Examples
  url: examples/kanye-rest-quote-example.json
- group: build
  href: https://artifacts.apis.io/kanye-rest/examples/kanye-rest-quote-list-example.json
  title: QuoteList Example
  type: Examples
  url: examples/kanye-rest-quote-list-example.json
- group: operate
  href: https://artifacts.apis.io/kanye-rest/rate-limits/kanye-rest-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kanye-rest-rate-limits.yml
created: '2026-05-28'
description: Free single-purpose REST API that returns random Kanye West quotes, dubbed "Kanye as a Service." Hosted on Cloudflare Workers, the API exposes a JSON endpoint, a plain-text endpoint, and a full-quotes-array endpoint. The underlying project is open source (MIT) under github.com/ajzbc/kanye.rest and is a popular example of a minimal "fun" public API.
examples:
- key_count: 1
  name: kanye.rest Quote Example
  slug: kanye-rest-quote-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kanye-rest.png
json_schemas:
- name: QuoteList
  property_count: 0
  slug: kanye-rest-quote-list
- name: Quote
  property_count: 1
  slug: kanye-rest-quote
json_structures:
- name: kanye.rest Quote List Structure
  property_count: 0
  slug: kanye-rest-quote-list-structure
- name: kanye.rest Quote Structure
  property_count: 1
  slug: kanye-rest-quote-structure
jsonld:
- class_count: 5
  name: Kanye Rest Context
  property_count: 2
  slug: kanye-rest-context
layout: provider
modified: '2026-10-06'
name: kanye.rest
nav: Providers
network: true
overview: 'kanye.rest is listed with 1 API on the [APIs.io](https://apis.io/) network: Quotes API. Tagged areas include Personality, Quotes, Open Source, Cloudflare Workers, and Public APIs.


  The kanye.rest catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  kanye.rest''s developer surface includes engineering blog, CLI, code examples, and 16 more developer resources.'
random_paper: 27
rate_limits:
- limit_count: 3
  name: kanye.rest Rate Limits
  slug: kanye-rest-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: kanye.rest — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: kanye-rest-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: kanye.rest API Rules
  rule_count: 43
  severity_counts:
    error: 14
    hint: 0
    info: 8
    warn: 21
  slug: kanye-rest-spectral-rules
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: base
      contribution: -1.99
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 19.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.5
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.0
    catalog_earned_first_party: 0.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 27.3
    contract_quality: 24.6
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 0.0
  previous_composite: 16.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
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
screenshot: https://apis.io/screenshots/kanye-rest/kanye-rest-2026-06-20T183915.png
security:
- kind: domain-security
  name: kanye.rest Domain Security
  slug: kanye-rest-domain-security
  summary_line: TLSv1.3
slug: kanye-rest
tags:
- Personality
- Quotes
- Open Source
- Cloudflare Workers
- Public APIs
website: https://kanye.rest
---
