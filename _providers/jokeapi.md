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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
  score: 22.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: JokeAPI Agentic Access
  operation_count: 10
  slug: jokeapi-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 3
apis:
- baseURL: https://v2.jokeapi.dev
  baseurl_source: declared
  description: Operations for retrieving and submitting jokes.
  name: JokeAPI Jokes API
  slug: jokeapi-jokes-api
- baseURL: https://v2.jokeapi.dev
  baseurl_source: declared
  conformant_ops: 3
  description: Operations describing the API surface — categories, flags, formats, languages.
  name: JokeAPI Metadata API
  slug: jokeapi-metadata-api
- baseURL: https://v2.jokeapi.dev
  baseurl_source: declared
  conformant_ops: 2
  description: Health and discovery endpoints.
  name: JokeAPI System API
  slug: jokeapi-system-api
artifact_total: 57
collections:
- collection_type: open
  name: Joke Jokes API
  slug: open-jokeapi-jokes-api
- collection_type: open
  name: Joke Jokes Metadata API
  slug: open-jokeapi-metadata-api
- collection_type: open
  name: Joke Jokes System API
  slug: open-jokeapi-system-api
- collection_type: open
  name: JokeAPI
  slug: open-jokeapi
common:
- group: company
  title: ''
  type: Blog
  url: https://jokeapi.dev/blog/
- group: agent
  href: https://artifacts.apis.io/jokeapi/agentic-access/jokeapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jokeapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jokeapi/security/jokeapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jokeapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jokeapi.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://jokeapi.dev/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Sv443-Network/JokeAPI
- group: build
  title: ''
  type: SourceCode
  url: https://git.sv443.net/sv443/JokeAPI-v2
- group: commercial
  title: ''
  type: License
  url: https://github.com/Sv443-Network/JokeAPI/blob/main/LICENSE.txt
- group: operate
  title: ''
  type: Discord
  url: https://dc.sv443.net/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sv443.net/
- group: other
  title: ''
  type: Sponsor
  url: https://github.com/sponsors/Sv443
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/jokeapi/refs/heads/main/openapi/jokeapi-openapi.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/jokeapi/refs/heads/main/json-schema/jokeapi-single-joke-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/jokeapi/refs/heads/main/json-ld/jokeapi-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/jokeapi/plans/jokeapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jokeapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jokeapi/rate-limits/jokeapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jokeapi-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/jokeapi/rules/jokeapi-spectral-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/jokeapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/jokeapi/vocabulary/jokeapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jokeapi-vocabulary.yml
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Sv443-Network
- group: commercial
  href: https://artifacts.apis.io/jokeapi/finops/jokeapi-finops.yml
  title: ''
  type: FinOps
  url: finops/jokeapi-finops.yml
created: '2026-05-28'
description: JokeAPI is a free, open source REST API that delivers consistently formatted jokes in JSON, XML, YAML, or plain text. It exposes seven joke categories (Any, Misc, Programming, Dark, Pun, Spooky, Christmas), six blacklist content flags (nsfw, religious, political, racist, sexist, explicit), and filters for language, joke type, ID range, contains-text search, amount, and safe-mode. No sign-up is required and CORS is enabled. The service is rate-limited at 120 requests per minute per IP (5 per minute on submissions) and is maintained by Sv443 under the MIT license. The canonical source lives on Sv443's own Git server, with this GitHub repo kept open for issues and the community wrapper-library index.
examples:
- key_count: 4
  name: JokeAPI Categories Response Example
  slug: jokeapi-categories-response-example
- key_count: 3
  name: JokeAPI Endpoints Response Example
  slug: jokeapi-endpoints-response-example
- key_count: 3
  name: JokeAPI Flags Response Example
  slug: jokeapi-flags-response-example
- key_count: 3
  name: JokeAPI Formats Response Example
  slug: jokeapi-formats-response-example
- key_count: 8
  name: JokeAPI Info Response Example
  slug: jokeapi-info-response-example
- key_count: 3
  name: JokeAPI Joke Batch Example
  slug: jokeapi-joke-batch-example
- key_count: 6
  name: JokeAPI Joke Flags Example
  slug: jokeapi-joke-flags-example
- key_count: 8
  name: JokeAPI Joke Submission Example
  slug: jokeapi-joke-submission-example
- key_count: 3
  name: JokeAPI Langcode Response Example
  slug: jokeapi-langcode-response-example
- key_count: 6
  name: JokeAPI Languages Response Example
  slug: jokeapi-languages-response-example
- key_count: 3
  name: JokeAPI Ping Response Example
  slug: jokeapi-ping-response-example
- key_count: 8
  name: JokeAPI Single Joke Example
  slug: jokeapi-single-joke-example
- key_count: 4
  name: JokeAPI Submission Response Example
  slug: jokeapi-submission-response-example
- key_count: 9
  name: JokeAPI Twopart Joke Example
  slug: jokeapi-twopart-joke-example
finops:
- has_sources: false
  method: generated
  name: JokeAPI Finops
  primary_unit: ''
  service_category: ''
  slug: jokeapi-finops
  template: true
image: https://sv443.net/cdn/jokeapi/icon_readme.png
json_schemas:
- name: CategoriesResponse
  property_count: 4
  slug: jokeapi-categories-response
- name: EndpointsResponse
  property_count: 3
  slug: jokeapi-endpoints-response
- name: FlagsResponse
  property_count: 3
  slug: jokeapi-flags-response
- name: FormatsResponse
  property_count: 3
  slug: jokeapi-formats-response
- name: InfoResponse
  property_count: 8
  slug: jokeapi-info-response
- name: JokeBatch
  property_count: 3
  slug: jokeapi-joke-batch
- name: JokeFlags
  property_count: 6
  slug: jokeapi-joke-flags
- name: JokeSubmission
  property_count: 8
  slug: jokeapi-joke-submission
- name: LangcodeResponse
  property_count: 3
  slug: jokeapi-langcode-response
- name: LanguagesResponse
  property_count: 6
  slug: jokeapi-languages-response
- name: PingResponse
  property_count: 3
  slug: jokeapi-ping-response
- name: SingleJoke
  property_count: 8
  slug: jokeapi-single-joke
- name: SubmissionResponse
  property_count: 4
  slug: jokeapi-submission-response
- name: TwopartJoke
  property_count: 9
  slug: jokeapi-twopart-joke
json_structures:
- name: JokeAPI Categories Response Structure
  property_count: 4
  slug: jokeapi-categories-response-structure
- name: JokeAPI Endpoints Response Structure
  property_count: 3
  slug: jokeapi-endpoints-response-structure
- name: JokeAPI Flags Response Structure
  property_count: 3
  slug: jokeapi-flags-response-structure
- name: JokeAPI Formats Response Structure
  property_count: 3
  slug: jokeapi-formats-response-structure
- name: JokeAPI Info Response Structure
  property_count: 8
  slug: jokeapi-info-response-structure
- name: JokeAPI Joke Batch Structure
  property_count: 3
  slug: jokeapi-joke-batch-structure
- name: JokeAPI Joke Flags Structure
  property_count: 6
  slug: jokeapi-joke-flags-structure
- name: JokeAPI Joke Submission Structure
  property_count: 8
  slug: jokeapi-joke-submission-structure
- name: JokeAPI Langcode Response Structure
  property_count: 3
  slug: jokeapi-langcode-response-structure
- name: JokeAPI Languages Response Structure
  property_count: 6
  slug: jokeapi-languages-response-structure
- name: JokeAPI Ping Response Structure
  property_count: 3
  slug: jokeapi-ping-response-structure
- name: JokeAPI Single Joke Structure
  property_count: 8
  slug: jokeapi-single-joke-structure
- name: JokeAPI Submission Response Structure
  property_count: 4
  slug: jokeapi-submission-response-structure
- name: JokeAPI Twopart Joke Structure
  property_count: 9
  slug: jokeapi-twopart-joke-structure
jsonld:
- class_count: 14
  name: Jokeapi Context
  property_count: 47
  slug: jokeapi-context
layout: provider
modified: '2026-10-06'
name: JokeAPI
nav: Providers
network: true
overview: 'JokeAPI is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Jokes API, Metadata API, and System API. Tagged areas include Jokes, Humor, Entertainment, Open Source, and REST API.


  The JokeAPI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  JokeAPI''s developer surface includes engineering blog, documentation, GitHub presence, and 18 more developer resources.'
plans:
- name: JokeAPI Plans Pricing
  plan_count: 2
  slug: jokeapi-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: JokeAPI Rate Limits
  slug: jokeapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: JokeAPI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: jokeapi-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: JokeAPI API Rules
  rule_count: 46
  severity_counts:
    error: 15
    hint: 0
    info: 10
    warn: 21
  slug: jokeapi-spectral-rules
score:
  band: emerging
  composite: 24.9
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
    base: 27.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.9
  coverage:
    artifact_dirs: 18
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 24.5
    developer_ergonomics: 32.6
    discoverability: 71.4
    operational_transparency: 23.8
  previous_composite: 24.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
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
screenshot: https://apis.io/screenshots/jokeapi/jokeapi-2026-06-20T183755.png
security:
- kind: domain-security
  name: JokeAPI Domain Security
  slug: jokeapi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: jokeapi
tags:
- Jokes
- Humor
- Entertainment
- Open Source
- REST API
- Public APIs
website: https://jokeapi.dev/
---
