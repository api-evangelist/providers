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
    error_semantics: derived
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
    pagination_ratio: paginated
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://programming-quotes-api.azurewebsites.net/api
  baseurl_source: declared
  description: Programming Quotes — JWT login / register exchange.
  name: Programming Quotes Authentication API
  slug: programming-quotes-authentication-api
- baseURL: https://programming-quotes-api.azurewebsites.net/api
  baseurl_source: declared
  description: Programming Quotes — Public read and authenticated write endpoints for quotes.
  name: Programming Quotes API
  slug: programming-quotes-quotes-api
artifact_total: 26
collections:
- collection_type: open
  name: Programming Quotes Authentication API
  slug: open-programming-quotes-authentication-api
- collection_type: open
  name: Programming Quotes API
  slug: open-programming-quotes-quotes-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/skolakoda/programming-quotes-api/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/skolakoda/programming-quotes-api/releases
- group: auth
  href: https://artifacts.apis.io/programming-quotes/security/programming-quotes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/programming-quotes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/skolakoda/programming-quotes-api
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/skolakoda/programming-quotes-api
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skolakoda
- group: commercial
  title: Unlicensed (community / open-source)
  type: License
  url: https://github.com/skolakoda/programming-quotes-api
- group: design
  href: https://artifacts.apis.io/programming-quotes/rules/programming-quotes-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/programming-quotes-rules.yml
- group: design
  href: https://artifacts.apis.io/programming-quotes/vocabulary/programming-quotes-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/programming-quotes-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/programming-quotes/json-ld/programming-quotes-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/programming-quotes-context.jsonld
created: '2026-05-28'
description: Free, open-source REST API serving a curated collection of programming-related quotes. Public endpoints return random quotes, paginated lists, author filters, and single quote lookups; authenticated endpoints support voting, favoriting, and quote authorship (CRUD). Originally seeded from the skolakoda community project on GitHub, the API is widely used as a demo data source and a free data feed for developer portfolio sites, tutorials, CLIs, and IDE extensions.
examples:
- key_count: 2
  name: Programming Quotes Auth Request Example
  slug: programming-quotes-auth-request-example
- key_count: 1
  name: Programming Quotes Auth Response Example
  slug: programming-quotes-auth-response-example
- key_count: 8
  name: Programming Quotes Quote Example
  slug: programming-quotes-quote-example
- key_count: 3
  name: Programming Quotes Quote Input Example
  slug: programming-quotes-quote-input-example
- key_count: 2
  name: Programming Quotes Quote Update Example
  slug: programming-quotes-quote-update-example
- key_count: 1
  name: Programming Quotes Vote Input Example
  slug: programming-quotes-vote-input-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/programming-quotes.png
json_schemas:
- name: AuthRequest
  property_count: 2
  slug: programming-quotes-auth-request
- name: AuthResponse
  property_count: 1
  slug: programming-quotes-auth-response
- name: QuoteInput
  property_count: 3
  slug: programming-quotes-quote-input
- name: Quote
  property_count: 8
  slug: programming-quotes-quote
- name: QuoteUpdate
  property_count: 3
  slug: programming-quotes-quote-update
- name: VoteInput
  property_count: 1
  slug: programming-quotes-vote-input
json_structures:
- name: Programming Quotes Auth Request Structure
  property_count: 2
  slug: programming-quotes-auth-request-structure
- name: Programming Quotes Auth Response Structure
  property_count: 1
  slug: programming-quotes-auth-response-structure
- name: Programming Quotes Quote Input Structure
  property_count: 3
  slug: programming-quotes-quote-input-structure
- name: Programming Quotes Quote Structure
  property_count: 8
  slug: programming-quotes-quote-structure
- name: Programming Quotes Quote Update Structure
  property_count: 3
  slug: programming-quotes-quote-update-structure
- name: Programming Quotes Vote Input Structure
  property_count: 1
  slug: programming-quotes-vote-input-structure
jsonld:
- class_count: 6
  name: Programming Quotes Context
  property_count: 12
  slug: programming-quotes-context
layout: provider
modified: '2026-09-16'
name: Programming Quotes
nav: Providers
network: true
overview: 'Programming Quotes is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Authentication API, and 1 more. Tagged areas include Personality, Public APIs, Open Source, Quotes, and Programming.


  The Programming Quotes catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Programming Quotes — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: programming-quotes-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Programming Quotes API Rules
  rule_count: 42
  severity_counts:
    error: 15
    hint: 0
    info: 3
    warn: 24
  slug: programming-quotes-rules
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.76
  coverage:
    artifact_dirs: 13
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 27.3
    contract_quality: 39.3
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 24.8
  provenance:
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/programming-quotes/programming-quotes-2026-06-20T192146.png
security:
- kind: domain-security
  name: Programming Quotes Domain Security
  slug: programming-quotes-domain-security
  summary_line: TLSv1.3 · DMARC
slug: programming-quotes
tags:
- Personality
- Public APIs
- Open Source
- Quotes
- Programming
- Developer Tools
---
