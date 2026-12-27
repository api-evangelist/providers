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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Searchwire provides SEO and keyword data APIs for agents, offering keyword search volume, Google SERP results, app store keyword rankings, domain registration status, and name checks.
  name: Searchwire API
  slug: searchwire-api
- description: 'Searchwire API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Searchwire API
  slug: searchwire-dev-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/searchwire-dev/rules/searchwire-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/searchwire-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/searchwire-dev/json-ld/searchwire-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/searchwire-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/searchwire-dev/vocabulary/searchwire-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/searchwire-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/searchwire-dev/data-model/searchwire-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/searchwire-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/searchwire-dev/conformance/searchwire-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/searchwire-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/searchwire-dev/llms/searchwire-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/searchwire-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/searchwire-dev/hosts/searchwire-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/searchwire-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/searchwire-dev/vendors/searchwire-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/searchwire-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://searchwire.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://searchwire.dev/privacy
- group: auth
  href: https://artifacts.apis.io/searchwire-dev/security/searchwire-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/searchwire-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://searchwire.dev/
coverage:
  checked: '2026-11-24'
  detail: Provider only offers an MCP endpoint and markdown llms.txt without a machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec.
  evidence:
  - status: 200
    url: https://searchwire.dev/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Searchwire provides SEO and keyword data APIs for agents, offering keyword search volume, Google SERP results, app store keyword rankings, domain registration status, and name checks. The service aggregates multiple public and commercial data sources behind a single API key, with free daily quotas and paid credit options. It supports both REST POST endpoints and an MCP toolset for integration into automation platforms.
json_schemas:
- name: PostV1AppsCompetitorsResponse
  property_count: 10
  slug: searchwire-dev-post-v1-apps-competitors-response
- name: PostV1AppsKeywordsRequest
  property_count: 7
  slug: searchwire-dev-post-v1-apps-keywords-request
- name: PostV1AppsKeywordsResponse
  property_count: 7
  slug: searchwire-dev-post-v1-apps-keywords-response
- name: PostV1AppsSearchResponse
  property_count: 11
  slug: searchwire-dev-post-v1-apps-search-response
- name: PostV1DomainsCheckResponse
  property_count: 6
  slug: searchwire-dev-post-v1-domains-check-response
- name: PostV1SerpRequest
  property_count: 5
  slug: searchwire-dev-post-v1-serp-request
jsonld:
- class_count: 20
  name: Searchwire Dev Context
  property_count: 52
  slug: searchwire-dev-context
layout: provider
modified: '2026-11-23'
name: Searchwire
nav: Providers
network: true
overview: 'Searchwire is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Keyword Data, Marketing, and Data.


  The Searchwire catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Searchwire API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: searchwire-dev-rules
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 18.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.77
  coverage:
    artifact_dirs: 15
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Searchwire Domain Security
  slug: searchwire-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: searchwire-dev
tags:
- SEO
- Keyword Data
- Marketing
- Data
website: https://searchwire.dev/
---
