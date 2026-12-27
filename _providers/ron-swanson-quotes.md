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
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Ron Swanson Quotes Agentic Access
  operation_count: 3
  slug: ron-swanson-quotes-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://ron-swanson-quotes.herokuapp.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Read-only operations that return one or more Ron Swanson quotes from the static quote corpus.
  name: Ron Swanson Quotes API
  slug: ron-swanson-quotes-quotes-api
artifact_total: 32
collections:
- collection_type: open
  name: Ron Swanson Quotes API
  slug: open-ron-swanson-quotes-quotes-api
- collection_type: open
  name: Ron Swanson Quotes API
  slug: open-ron-swanson-quotes
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/jamesseanwright/ron-swanson-quotes/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/jamesseanwright/ron-swanson-quotes/releases
- group: agent
  href: https://artifacts.apis.io/ron-swanson-quotes/agentic-access/ron-swanson-quotes-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ron-swanson-quotes-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ron-swanson-quotes/security/ron-swanson-quotes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ron-swanson-quotes-domain-security.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/jamesseanwright/ron-swanson-quotes
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/jamesseanwright/ron-swanson-quotes#ron-swanson-quotes-api
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/jamesseanwright/ron-swanson-quotes/blob/master/CHANGELOG.md
- group: auth
  title: No Authentication Required
  type: Authentication
  url: https://github.com/jamesseanwright/ron-swanson-quotes#ron-swanson-quotes-api
- group: operate
  title: Per-Client Rate Limit Headers
  type: RateLimits
  url: https://github.com/jamesseanwright/ron-swanson-quotes#ron-swanson-quotes-api
- group: build
  title: Hubot Swanson (npm) - Chatbot Integration by Author
  type: SDKs
  url: https://github.com/jamesseanwright/hubot-swanson
- group: build
  title: Browser JavaScript Demo (JSFiddle)
  type: CodeExamples
  url: http://jsfiddle.net/7g2w4dhc/27/
- group: commercial
  title: Apache License 2.0
  type: License
  url: https://github.com/jamesseanwright/ron-swanson-quotes/blob/master/LICENCE
- group: design
  href: https://artifacts.apis.io/ron-swanson-quotes/rules/ron-swanson-quotes-rules.yml
  title: Ron Swanson Quotes Spectral Ruleset
  type: SpectralRules
  url: rules/ron-swanson-quotes-rules.yml
- group: design
  href: https://artifacts.apis.io/ron-swanson-quotes/json-ld/ron-swanson-quotes-context.jsonld
  title: Ron Swanson Quotes JSON-LD Context
  type: JSONLD
  url: json-ld/ron-swanson-quotes-context.jsonld
- group: design
  href: https://artifacts.apis.io/ron-swanson-quotes/vocabulary/ron-swanson-quotes-vocabulary.yml
  title: Ron Swanson Quotes Vocabulary
  type: Vocabulary
  url: vocabulary/ron-swanson-quotes-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/ron-swanson-quotes/terms/ron-swanson-quotes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ron-swanson-quotes-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/ron-swanson-quotes/data-license/ron-swanson-quotes-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ron-swanson-quotes-data-license.yml
created: '2026-05-28'
description: A community-built, open source HTTP API that returns Ron Swanson quotes from the NBC television series Parks and Recreation. Returns one or more quotes per request as a JSON array of strings, with an optional case-insensitive full-text search over the quote corpus. The service is a small Node.js / TypeScript Express app authored by James Wright and hosted on Heroku.
examples:
- key_count: 2
  name: Ron Swanson Quotes Rate Limit Error Example
  slug: ron-swanson-quotes-rate-limit-error-example
features:
- description: Return a single random Ron Swanson quote as a one-element JSON array.
  name: Random Quote
- description: Return N random Ron Swanson quotes in a single response via /quotes/{count}.
  name: Batch Random Quotes
- description: Search the quote corpus for a substring with case-insensitive matching via /quotes/search/{term}; returns every matching quote.
  name: Full-Text Search
- description: Public endpoint with no API key, OAuth, or signup required.
  name: No Authentication
- description: Access-Control-Allow-Origin is set to * so the API can be called directly from any browser-based frontend without a proxy.
  name: CORS Enabled
- description: Live OpenAPI 3.0 specification served by the API itself at GET /v2/schema, contributed by Chris Gali.
  name: Self-Describing OpenAPI 3.0 Schema
- description: Standard X-RateLimit-Limit / X-RateLimit-Remaining / X-RateLimit-Reset headers are returned on every response.
  name: Rate Limit Headers
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ron-swanson-quotes.png
integrations:
- description: Official Hubot script (hubot-swanson, by the API author) that pulls quotes into Hubot-powered chatops bots.
  name: Hubot
- description: Service is deployed on the Heroku platform; the production host is ron-swanson-quotes.herokuapp.com.
  name: Heroku
- description: Multiple community-built Amazon Alexa skills consume this API to read Ron Swanson quotes on Echo devices.
  name: Alexa Skills
- description: Used as a quote source by various community chatbots.
  name: Slack and Discord Bots
json_schemas:
- name: QuoteList
  property_count: 0
  slug: ron-swanson-quotes-quote-list
- name: Quote
  property_count: 0
  slug: ron-swanson-quotes-quote
- name: RateLimitError
  property_count: 2
  slug: ron-swanson-quotes-rate-limit-error
json_structures:
- name: Ron Swanson Quotes Quote List Structure
  property_count: 0
  slug: ron-swanson-quotes-quote-list-structure
- name: Ron Swanson Quotes Quote Structure
  property_count: 0
  slug: ron-swanson-quotes-quote-structure
- name: Ron Swanson Quotes Rate Limit Error Structure
  property_count: 2
  slug: ron-swanson-quotes-rate-limit-error-structure
jsonld:
- class_count: 4
  name: Ron Swanson Quotes Context
  property_count: 6
  slug: ron-swanson-quotes-context
layout: provider
modified: '2026-09-16'
name: Ron Swanson Quotes
nav: Providers
network: true
overview: 'Ron Swanson Quotes publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Entertainment, Television, Parks and Recreation, Quotes, and Open Source.


  The Ron Swanson Quotes catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Ron Swanson Quotes'' developer surface includes documentation, changelog, authentication, code examples, and 14 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Ron Swanson Quotes — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: ron-swanson-quotes-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Ron Swanson Quotes API Rules
  rule_count: 37
  severity_counts:
    error: 17
    hint: 0
    info: 6
    warn: 14
  slug: ron-swanson-quotes-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 36.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.89
  coverage:
    artifact_dirs: 14
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 66.0
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 35.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ron-swanson-quotes/ron-swanson-quotes-2026-06-20T193218.png
security:
- kind: domain-security
  name: Ron Swanson Quotes Domain Security
  slug: ron-swanson-quotes-domain-security
  summary_line: DNSSEC
slug: ron-swanson-quotes
tags:
- Entertainment
- Television
- Parks and Recreation
- Quotes
- Open Source
- Public APIs
- Node.js
- TypeScript
- Heroku
- REST
use_cases:
- description: Widely used in beginner Node.js, JavaScript, and HTTP tutorials and bootcamp coursework as a friendly, no-auth public API to learn fetch, async/await, and JSON parsing.
  name: API Tutorial Fixture
- description: Powers Alexa skills and other voice-assistant demos that deliver a Ron Swanson quote on request.
  name: Voice Assistant Skill
- description: Supplies the underlying quote source for Hubot, Slack, and Discord bot examples (see hubot-swanson npm package by the same author).
  name: Chatbot Integration
- description: CORS-enabled endpoint makes it suitable for in-browser SPA demos (React, Vue, Svelte) without requiring a backend proxy.
  name: Frontend Demo App
- description: Stable shape and no auth make it a practical test target for HTTP-client libraries and SDK generators.
  name: API Client Library Test Target
- description: Used in conference talks and workshops to illustrate REST, OpenAPI-from-code, and API mocking concepts.
  name: Workshop and Conference Demo
---
