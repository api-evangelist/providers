---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
  score: 20.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: IndieAPIs offers a curated marketplace of 96 REST APIs across various domains, accessible via a single API key and documented at the developer portal.
  name: IndieAPIs Marketplace
  slug: indieapis-marketplace
- baseURL: https://api.indieapis.com
  baseurl_source: declared
  description: IndieAPIs API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-09); not the provider's own document.
  name: IndieAPIs API
  slug: indieapis-com-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/indieapis-com/plans/indieapis-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/indieapis-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/indieapis-com/rules/indieapis-com-rules.yml
  title: ''
  type: Spectral
  url: rules/indieapis-com-rules.yml
- group: design
  href: https://artifacts.apis.io/indieapis-com/json-ld/indieapis-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/indieapis-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/indieapis-com/vocabulary/indieapis-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/indieapis-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/indieapis-com/data-model/indieapis-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/indieapis-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/indieapis-com/authentication/indieapis-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/indieapis-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/indieapis-com/conformance/indieapis-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/indieapis-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/indieapis-com/llms/indieapis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/indieapis-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/indieapis-com/mcp/indieapis-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/indieapis-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/indieapis-com/hosts/indieapis-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indieapis-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/indieapis-com/vendors/indieapis-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/indieapis-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://indieapis.com/category/developer
- group: auth
  href: https://artifacts.apis.io/indieapis-com/security/indieapis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indieapis-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://indieapis.com
- group: docs
  title: ''
  type: Documentation
  url: https://indieapis.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://indieapis.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://indieapis.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://indieapis.com/privacy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://indieapis.com/mcp
  - status: 200
    url: https://indieapis.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-09'
description: IndieAPIs provides a curated marketplace of 96 clean REST APIs across domains such as sports, finance, automotive, and AI tools. Developers can access these APIs with a single API key, benefiting from hard monthly caps, free starter plans, and dynamic MCP configurations for agents. The platform offers documentation, pricing details, and a publishing portal for vetted third‑party APIs, all accessible via https://api.indieapis.com/v1.
image: https://indieapis.com/images/og-indieapis.png
json_schemas:
- name: GetCountriesResponse
  property_count: 3
  slug: indieapis-com-get-countries-response
- name: GetDnsResponse
  property_count: 4
  slug: indieapis-com-get-dns-response
- name: GetExercisesResponse
  property_count: 3
  slug: indieapis-com-get-exercises-response
- name: GetHeadersResponse
  property_count: 2
  slug: indieapis-com-get-headers-response
- name: GetInfoResponse
  property_count: 4
  slug: indieapis-com-get-info-response
- name: GetPartsResponse
  property_count: 5
  slug: indieapis-com-get-parts-response
jsonld:
- class_count: 13
  name: Indieapis Com Context
  property_count: 20
  slug: indieapis-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at indieapis.com requiring an API key.
  name: IndieAPIs MCP Server
  slug: indieapis-com-mcp-yml
modified: '2026-12-09'
name: IndieAPIs
nav: Providers
network: true
overview: 'IndieAPIs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Developer Tools, and Artificial Intelligence.


  The IndieAPIs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IndieAPIs'' developer surface includes authentication, documentation, pricing, and 15 more developer resources.'
plans:
- name: IndieAPIs Plans Pricing
  plan_count: 4
  slug: indieapis-com-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: IndieAPIs API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: indieapis-com-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 31.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.45
  coverage:
    artifact_dirs: 18
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 30.2
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 32.4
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: IndieAPIs Authentication
  slug: indieapis-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: IndieAPIs Domain Security
  slug: indieapis-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: indieapis-com
tags:
- Company
- Marketplace
- Developer Tools
- Artificial Intelligence
website: https://indieapis.com
---
