---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Ola CV API provides RESTful endpoints for managing contacts, domains, DNS zones, and billing. Documentation is at https://docs.ola.cv/.
  name: Ola CV API
  slug: ola-cv-api
- baseURL: https://ola.cv
  baseurl_source: declared
  description: 'Ola CV API as documented publicly: 21 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Ola CV API
  slug: olacv-api
artifact_total: 15
asyncapis:
- description: ''
  name: Olacv Webhooks
  slug: olacv-webhooks
common:
- group: other
  href: https://artifacts.apis.io/olacv/vendors/olacv-vendors.yml
  title: ''
  type: Vendors
  url: vendors/olacv-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/olacv/plans/olacv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/olacv-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/olacv/rules/olacv-rules.yml
  title: ''
  type: Spectral
  url: rules/olacv-rules.yml
- group: design
  href: https://artifacts.apis.io/olacv/json-ld/olacv-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/olacv-context.jsonld
- group: design
  href: https://artifacts.apis.io/olacv/vocabulary/olacv-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/olacv-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/olacv/asyncapi/olacv-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/olacv-webhooks.yml
- group: design
  href: https://artifacts.apis.io/olacv/data-model/olacv-data-model.yml
  title: ''
  type: DataModel
  url: data-model/olacv-data-model.yml
- group: design
  href: https://artifacts.apis.io/olacv/conventions/olacv-conventions.yml
  title: ''
  type: Conventions
  url: conventions/olacv-conventions.yml
- group: auth
  href: https://artifacts.apis.io/olacv/authentication/olacv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/olacv-authentication.yml
- group: design
  href: https://artifacts.apis.io/olacv/conformance/olacv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/olacv-conformance.yml
- group: agent
  href: https://artifacts.apis.io/olacv/llms/olacv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/olacv-llms.txt
- group: agent
  href: https://artifacts.apis.io/olacv/mcp/olacv-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/olacv-mcp.yml
- group: agent
  href: https://artifacts.apis.io/olacv/well-known/olacv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/olacv-well-known.yml
- group: other
  href: https://artifacts.apis.io/olacv/hosts/olacv-hosts.yml
  title: ''
  type: Hosts
  url: hosts/olacv-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://api.ola.cv/webhooks
- group: operate
  title: ''
  type: Support
  url: https://support.ola.cv/
- group: commercial
  title: ''
  type: Pricing
  url: https://ola.cv/pricing
- group: start
  title: ''
  type: Login
  url: https://ola.cv/login
- group: company
  title: ''
  type: Blog
  url: https://pages.ola.cv/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ola.cv/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ola.cv/
- group: auth
  href: https://artifacts.apis.io/olacv/security/olacv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olacv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ola.cv/
coverage:
  checked: '2026-11-16'
  detail: Documentation is HTML only and no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found.
  evidence:
  - status: 404
    url: https://api.ola.cv/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Ola CV operates the .cv domain registry, offering registration, renewal, and premium marketplace services for the Cabo Verde country-code top-level domain. The platform provides an API and MCP integration for managing contacts, domains, DNS zones, and billing, targeting professionals who want a concise, memorable web address for personal branding, resumes, and portfolios. Pricing starts at $10 per year for standard domains, with premium short names available at higher rates. The service includes brand protection tools, a Discord community, and documentation for developers.
image: https://ola.cv/assets/og/olacv-home-dark-og.png
json_schemas:
- name: GetApiV1DomainsResponse
  property_count: 2
  slug: olacv-get-api-v1-domains-response
- name: PatchApiV1ContactsIdRequest
  property_count: 10
  slug: olacv-patch-api-v1-contacts-id-request
- name: PostApiV1ContactsResponse
  property_count: 3
  slug: olacv-post-api-v1-contacts-response
- name: PostApiV1DomainsCheckResponse
  property_count: 2
  slug: olacv-post-api-v1-domains-check-response
- name: PostApiV1TransfersResponse
  property_count: 2
  slug: olacv-post-api-v1-transfers-response
- name: PutApiV1DomainsIdContactsRequest
  property_count: 4
  slug: olacv-put-api-v1-domains-id-contacts-request
jsonld:
- class_count: 29
  name: Olacv Context
  property_count: 28
  slug: olacv-context
layout: provider
mcp_servers:
- description: Remote MCP server at ola.cv requiring OAuth.
  name: Ola CV MCP Server
  slug: olacv-mcp-yml
modified: '2026-11-16'
name: Ola CV
nav: Providers
network: true
overview: 'Ola CV is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Domain Registry, Marketplace, Premium Domains, API Integration, and Registrar Partnership.


  The Ola CV catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ola CV''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: Ola CV Plans Pricing
  plan_count: 8
  slug: olacv-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Ola CV API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: olacv-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 18.4
      score: 11.6
      weight: 0.15
    base: 36.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.6
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 39.5
    discoverability: 76.7
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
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
    regime: Education & Research
    regime_id: education
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ola CV Authentication
  slug: olacv-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ola CV Domain Security
  slug: olacv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: olacv
tags:
- Domain Registry
- Marketplace
- Premium Domains
- API Integration
- Registrar Partnership
- Professional Branding
website: https://ola.cv/
---
