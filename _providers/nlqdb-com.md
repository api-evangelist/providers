---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: nlqdb provides an HTTP API for querying and managing autonomous databases. Documentation is at https://docs.nlqdb.com/reference/http-api/.
  name: nlqdb API
  slug: nlqdb-api
- description: 'nlqdb API as documented publicly: 27 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: nlqdb API
  slug: nlqdb-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/nlqdb-com/plans/nlqdb-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nlqdb-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nlqdb-com/rules/nlqdb-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nlqdb-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nlqdb-com/json-ld/nlqdb-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nlqdb-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nlqdb-com/vocabulary/nlqdb-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nlqdb-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nlqdb-com/data-model/nlqdb-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nlqdb-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nlqdb-com/conventions/nlqdb-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nlqdb-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/nlqdb-com/conventions/nlqdb-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nlqdb-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/nlqdb-com/conformance/nlqdb-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nlqdb-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nlqdb-com/llms/nlqdb-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nlqdb-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/nlqdb-com/well-known/nlqdb-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nlqdb-com-security.txt
- group: auth
  href: https://artifacts.apis.io/nlqdb-com/well-known/nlqdb-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nlqdb-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/nlqdb-com/well-known/nlqdb-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nlqdb-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nlqdb-com/hosts/nlqdb-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nlqdb-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nlqdb-com/vendors/nlqdb-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nlqdb-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://nlqdb.com/security/hall-of-fame/
- group: start
  title: ''
  type: Login
  url: https://nlqdb.com/auth/sign-in/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nlqdb.com/reference/sdk/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nlqdb.com/tutorials/html/
- group: auth
  href: https://artifacts.apis.io/nlqdb-com/security/nlqdb-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nlqdb-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nlqdb-com/security/nlqdb-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nlqdb-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nlqdb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nlqdb.com/
- group: company
  title: ''
  type: Blog
  url: https://nlqdb.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://nlqdb.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nlqdb.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nlqdb.com/privacy/
coverage:
  checked: '2026-11-19'
  detail: The provider's documentation pages are public but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract is published.
  evidence:
  - status: 200
    url: https://docs.nlqdb.com/reference/http-api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: nlqdb provides an autonomous database platform that eliminates the need for traditional data modeling. Users can simply write rows and let the system infer schema, evolve it as the application changes, and maintain performance. The service offers a web interface, API keys, and a CLI, supporting quick start guides, pricing plans, and integrations. It targets developers building apps ranging from simple trackers to complex business tools, emphasizing ease of use, real‑time schema evolution, and transparent change logs. nlqdb aims to simplify database management for both hobbyists and enterprises, offering a free pre‑beta tier and scalable paid options.
image: https://nlqdb.com/og/agents.png
json_schemas:
- name: PostV1DbConnectRequest
  property_count: 1
  slug: nlqdb-com-post-v1-db-connect-request
- name: PostV1GrantsRequest
  property_count: 1
  slug: nlqdb-com-post-v1-grants-request
- name: PostV1GrantsResponse
  property_count: 1
  slug: nlqdb-com-post-v1-grants-response
- name: PostV1KeysRequest
  property_count: 1
  slug: nlqdb-com-post-v1-keys-request
- name: PostV1KeysResponse
  property_count: 1
  slug: nlqdb-com-post-v1-keys-response
- name: PostV1OauthMcpCallbackRequest
  property_count: 1
  slug: nlqdb-com-post-v1-oauth-mcp-callback-request
jsonld:
- class_count: 27
  name: Nlqdb Com Context
  property_count: 22
  slug: nlqdb-com-context
layout: provider
modified: '2026-11-19'
name: nlqdb
nav: Providers
network: true
overview: 'nlqdb is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Database, Autonomous, NoSQL, Developer Tools, and Software-as-a-Service.


  The nlqdb catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  nlqdb''s developer surface includes API reference, getting-started guide, documentation, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: nlqdb Plans Pricing
  plan_count: 3
  slug: nlqdb-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: nlqdb API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: nlqdb-com-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 36.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.83
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: nlqdb Domain Security
  slug: nlqdb-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: nlqdb Vulnerability Disclosure
  slug: nlqdb-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nlqdb-com
tags:
- Database
- Autonomous
- NoSQL
- Developer Tools
- Software-as-a-Service
website: https://nlqdb.com/
---
