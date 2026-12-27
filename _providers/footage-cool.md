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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 18.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Footage.cool provides a dataset catalog API as documented in their guides page.
  name: footage-cool API
  slug: footage-cool-api-2
- description: 'footage.cool API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: footage.cool API
  slug: footage-cool-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/footage-cool/rules/footage-cool-rules.yml
  title: ''
  type: Spectral
  url: rules/footage-cool-rules.yml
- group: design
  href: https://artifacts.apis.io/footage-cool/json-ld/footage-cool-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/footage-cool-context.jsonld
- group: design
  href: https://artifacts.apis.io/footage-cool/vocabulary/footage-cool-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/footage-cool-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/footage-cool/data-model/footage-cool-data-model.yml
  title: ''
  type: DataModel
  url: data-model/footage-cool-data-model.yml
- group: design
  href: https://artifacts.apis.io/footage-cool/conformance/footage-cool-conformance.yml
  title: ''
  type: Conformance
  url: conformance/footage-cool-conformance.yml
- group: agent
  href: https://artifacts.apis.io/footage-cool/llms/footage-cool-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/footage-cool-llms.txt
- group: agent
  href: https://artifacts.apis.io/footage-cool/mcp/footage-cool-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/footage-cool-mcp.yml
- group: other
  href: https://artifacts.apis.io/footage-cool/hosts/footage-cool-hosts.yml
  title: ''
  type: Hosts
  url: hosts/footage-cool-hosts.yml
- group: other
  href: https://artifacts.apis.io/footage-cool/vendors/footage-cool-vendors.yml
  title: ''
  type: Vendors
  url: vendors/footage-cool-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.footage.cool/guides
- group: auth
  href: https://artifacts.apis.io/footage-cool/security/footage-cool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/footage-cool-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.footage.cool/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.footage.cool/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.footage.cool/privacy
coverage:
  checked: '2026-11-08'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API host or documentation pages.
  evidence:
  - status: 0
    url: https://api.footage.cool/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Footage.cool is a cinematic stock footage marketplace operated by filmmaker Phil Maher. It offers over 54,000 high‑quality clips, primarily 4K, shot between 2014‑2024 across locations like Baja California, the Colorado Rockies, and the California coast. Customers can license clips directly from the creator, avoiding marketplace middlemen, with transparent pricing and instant download.
image: https://www.footage.cool/assets/og-image.jpg
json_schemas:
- name: GetApiDatasetsOrdersOrdertokenResponse
  property_count: 2
  slug: footage-cool-get-api-datasets-orders-ordertoken-response
- name: PostApiDatasetsAcceptRequest
  property_count: 5
  slug: footage-cool-post-api-datasets-accept-request
- name: PostApiDatasetsCheckoutResponse
  property_count: 2
  slug: footage-cool-post-api-datasets-checkout-response
- name: PostApiDatasetsQuotesRequest
  property_count: 6
  slug: footage-cool-post-api-datasets-quotes-request
- name: PostApiDatasetsQuotesResponse
  property_count: 3
  slug: footage-cool-post-api-datasets-quotes-response
- name: PostApiDatasetsScopeRequest
  property_count: 3
  slug: footage-cool-post-api-datasets-scope-request
jsonld:
- class_count: 11
  name: Footage Cool Context
  property_count: 20
  slug: footage-cool-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.footage.cool.
  name: footage.cool MCP Server
  slug: footage-cool-mcp-yml
modified: '2026-11-08'
name: footage.cool
nav: Providers
network: true
overview: 'footage.cool is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Stock Footage, Cinematic, Direct Licensing, Phil Maher, and Media.


  The footage.cool catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  footage.cool''s developer surface includes documentation and 13 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: footage.cool API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 1
  slug: footage-cool-rules
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 21.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.14
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 21.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/footage-cool/footage-cool-2026-12-08T210403.png
security:
- kind: domain-security
  name: footage.cool Domain Security
  slug: footage-cool-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: footage-cool
tags:
- Stock Footage
- Cinematic
- Direct Licensing
- Phil Maher
- Media
website: https://www.footage.cool/
---
