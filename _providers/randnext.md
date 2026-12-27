---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: RandNext Agentic Access
  operation_count: 64
  slug: randnext-agentic-access
  summary_line: 64 operations · 3 acting
api_count: 1
apis:
- baseURL: https://randnext.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Draws API from RandNext — 6 operation(s) for draws.
  name: RandNext Draws API
  slug: randnext-draws-api
- baseURL: https://randnext.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from RandNext — 1 operation(s) for health.
  name: RandNext Health API
  slug: randnext-health-api
- baseURL: https://randnext.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Jokes API from RandNext — 3 operation(s) for jokes.
  name: RandNext Jokes API
  slug: randnext-jokes-api
- baseURL: https://randnext.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Questions API from RandNext — 3 operation(s) for questions.
  name: RandNext Questions API
  slug: randnext-questions-api
- baseURL: https://randnext.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Quotes API from RandNext — 3 operation(s) for quotes.
  name: RandNext Quotes API
  slug: randnext-quotes-api
- baseURL: https://randnext.com
  baseurl_source: declared
  conformant_ops: 31
  description: The Tools API from RandNext — 44 operation(s) for tools.
  name: RandNext Tools API
  slug: randnext-tools-api
- baseURL: https://randnext.com
  baseurl_source: declared
  description: The Words API from RandNext — 3 operation(s) for words.
  name: RandNext Words API
  slug: randnext-words-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/randnext/agentic-access/randnext-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/randnext-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/randnext/rules/randnext-rules.yml
  title: ''
  type: Spectral
  url: rules/randnext-rules.yml
- group: design
  href: https://artifacts.apis.io/randnext/json-ld/randnext-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/randnext-context.jsonld
- group: design
  href: https://artifacts.apis.io/randnext/vocabulary/randnext-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/randnext-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/randnext/data-model/randnext-data-model.yml
  title: ''
  type: DataModel
  url: data-model/randnext-data-model.yml
- group: design
  href: https://artifacts.apis.io/randnext/errors/randnext-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/randnext-problem-types.yml
- group: design
  href: https://artifacts.apis.io/randnext/conformance/randnext-conformance.yml
  title: ''
  type: Conformance
  url: conformance/randnext-conformance.yml
- group: other
  href: https://artifacts.apis.io/randnext/hosts/randnext-hosts.yml
  title: ''
  type: Hosts
  url: hosts/randnext-hosts.yml
- group: other
  href: https://artifacts.apis.io/randnext/vendors/randnext-vendors.yml
  title: ''
  type: Vendors
  url: vendors/randnext-vendors.yml
- group: auth
  href: https://artifacts.apis.io/randnext/authentication/randnext-authentication.yml
  title: ''
  type: Authentication
  url: authentication/randnext-authentication.yml
- group: auth
  href: https://artifacts.apis.io/randnext/security/randnext-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/randnext-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://randnext.com
- group: docs
  title: ''
  type: Documentation
  url: https://randnext.com/generators
- group: docs
  title: ''
  type: APIReference
  url: https://randnext.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://randnext.com
created: '2026-10-28'
description: RandNext provides a collection of free random data generators accessible via a simple HTTP API. The service offers 48 distinct endpoints delivering random jokes, emojis, quotes, names, passwords, colors, and many other fun or utility values. All endpoints are publicly available without authentication, returning JSON responses suitable for integration into applications, games, or testing environments. The platform emphasizes ease of use, low latency, and a broad variety of random content to support developers and creators looking for quick, unpredictable data.
image: https://randnext.com/opengraph-image
json_schemas:
- name: Draw
  property_count: 29
  slug: randnext-draw
- name: DrawSettings
  property_count: 2
  slug: randnext-draw-settings
- name: Item
  property_count: 13
  slug: randnext-item
- name: ToolResponse
  property_count: 4
  slug: randnext-tool-response
jsonld:
- class_count: 5
  name: Randnext Context
  property_count: 46
  slug: randnext-context
layout: provider
modified: '2026-10-28'
name: RandNext
nav: Providers
network: true
overview: 'RandNext publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Draws API, Health API, Jokes API, and 4 more. Tagged areas include Company, Random, Generator, and Fun.


  The RandNext catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RandNext''s developer surface includes authentication, documentation, API reference, getting-started guide, and 11 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: RandNext API Rules
  rule_count: 10
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 3
  slug: randnext-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.89
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 67.0
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
screenshot: https://apis.io/screenshots/randnext/randnext-2026-11-03T141937.png
security:
- kind: authentication
  name: RandNext Authentication
  slug: randnext-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: RandNext Domain Security
  slug: randnext-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: randnext
tags:
- Company
- Random
- Generator
- Fun
website: https://randnext.com
---
