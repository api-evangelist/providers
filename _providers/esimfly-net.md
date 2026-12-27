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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://esimfly.net
  baseurl_source: declared
  description: 'eSIMfly API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: eSIMfly API
  slug: esimfly-net-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/esimfly-net/capabilities/esimfly-net-capability-edges.yml
  title: eSIMfly Business Capability Map
  type: CapabilityMap
  url: capabilities/esimfly-net-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/esimfly-net/rules/esimfly-net-rules.yml
  title: ''
  type: Spectral
  url: rules/esimfly-net-rules.yml
- group: design
  href: https://artifacts.apis.io/esimfly-net/json-ld/esimfly-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/esimfly-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/esimfly-net/vocabulary/esimfly-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/esimfly-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/esimfly-net/data-model/esimfly-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/esimfly-net-data-model.yml
- group: auth
  href: https://artifacts.apis.io/esimfly-net/authentication/esimfly-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/esimfly-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/esimfly-net/conformance/esimfly-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/esimfly-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/esimfly-net/llms/esimfly-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/esimfly-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/esimfly-net/mcp/esimfly-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/esimfly-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/esimfly-net/well-known/esimfly-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/esimfly-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/esimfly-net/hosts/esimfly-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esimfly-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/esimfly-net/vendors/esimfly-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/esimfly-net-vendors.yml
- group: build
  href: https://artifacts.apis.io/esimfly-net/packages/esimfly-net-packages.yml
  title: ''
  type: Packages
  url: packages/esimfly-net-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://esimfly.net/terms
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@esimfly/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://esimfly.net/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://esimfly.net/pricing
- group: start
  title: ''
  type: Login
  url: https://esimfly.net/login
- group: company
  title: ''
  type: Blog
  url: https://blog.esimfly.net
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.esimfly.net/docs/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.esimfly.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.esimfly.net</a
- group: auth
  href: https://artifacts.apis.io/esimfly-net/security/esimfly-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esimfly-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://esimfly.net/
coverage:
  checked: '2026-11-07'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://docs.esimfly.net/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: eSIMfly provides global eSIM solutions for international travelers, offering instant connectivity in over 200 countries with affordable data plans. Customers can activate eSIMs quickly, avoid roaming charges, and manage plans via a web portal. The company emphasizes easy setup, 24/7 support, and a focus on seamless travel connectivity.
image: https://esimfly.net/og-image.png
json_schemas:
- name: GetApiV1BusinessEsimsPackagesResponse
  property_count: 26
  slug: esimfly-net-get-api-v1-business-esims-packages-response
- name: GetApiV1BusinessWebhooksResponse
  property_count: 4
  slug: esimfly-net-get-api-v1-business-webhooks-response
- name: GetEsimsPackagesResponse
  property_count: 26
  slug: esimfly-net-get-esims-packages-response
- name: GetEsimsUsageQueryResponse
  property_count: 2
  slug: esimfly-net-get-esims-usage-query-response
- name: PutApiV1BusinessWebhooksRequest
  property_count: 2
  slug: esimfly-net-put-api-v1-business-webhooks-request
- name: PutApiV1BusinessWebhooksResponse
  property_count: 4
  slug: esimfly-net-put-api-v1-business-webhooks-response
jsonld:
- class_count: 9
  name: Esimfly Net Context
  property_count: 17
  slug: esimfly-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.esimfly.net.
  name: eSIMfly MCP Server
  slug: esimfly-net-mcp-yml
modified: '2026-11-07'
name: eSIMfly
nav: Providers
network: true
overview: 'eSIMfly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, eSIM, Travel, Connectivity, and Telecommunications.


  The eSIMfly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  eSIMfly''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: eSIMfly API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: esimfly-net-rules
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 20.4
      score: 12.5
      weight: 0.15
    base: 28.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.28
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: eSIMfly Authentication
  slug: esimfly-net-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: eSIMfly Domain Security
  slug: esimfly-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: esimfly-net
tags:
- Company
- eSIM
- Travel
- Connectivity
- Telecommunications
website: https://esimfly.net/
---
