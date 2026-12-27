---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.wasabil.com
  baseurl_source: declared
  description: Wasabil API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Wasabil API
  slug: wasabil-com-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/wasabil-com/plans/wasabil-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wasabil-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wasabil-com/rules/wasabil-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wasabil-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wasabil-com/json-ld/wasabil-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wasabil-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wasabil-com/vocabulary/wasabil-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wasabil-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wasabil-com/data-model/wasabil-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wasabil-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/wasabil-com/conformance/wasabil-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wasabil-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wasabil-com/llms/wasabil-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wasabil-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/wasabil-com/mcp/wasabil-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wasabil-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wasabil-com/well-known/wasabil-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wasabil-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wasabil-com/hosts/wasabil-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wasabil-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wasabil-com/vendors/wasabil-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wasabil-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wasabil-com/security/wasabil-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wasabil-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wasabil.com/
- group: company
  title: ''
  type: Blog
  url: https://wasabil.com/blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wasabil.com/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://wasabil.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wasabil.com/terminos-y-condiciones/
coverage:
  checked: '2026-11-28'
  detail: The developer portal lists the API but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://wasabil.com/developers/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Wasabil provides electronic invoicing and financial management solutions for Chilean companies, enabling issuance of purchase invoices for foreign digital services, VAT credit documentation, and streamlined accounting. Backed by Platanus Ventures and Start-Up Chile, the platform aims to support growing businesses across Latin America with comprehensive fintech tools.
image: https://wasabil.com/assets/og-default.jpg
json_schemas:
- name: PostApiDocumentsRequest
  property_count: 4
  slug: wasabil-com-post-api-documents-request
jsonld:
- class_count: 1
  name: Wasabil Com Context
  property_count: 4
  slug: wasabil-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.wasabil.com requiring OAuth.
  name: Wasabil MCP Server
  slug: wasabil-com-mcp-yml
modified: '2026-11-28'
name: Wasabil
nav: Providers
network: true
overview: 'Wasabil is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Invoicing, Latin America, and Software-as-a-Service.


  The Wasabil catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wasabil''s developer surface includes engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Wasabil Plans Pricing
  plan_count: 3
  slug: wasabil-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Wasabil API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: wasabil-com-rules
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 25.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.44
  coverage:
    artifact_dirs: 17
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.4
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
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wasabil Domain Security
  slug: wasabil-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wasabil-com
tags:
- Fintech
- Invoicing
- Latin America
- Software-as-a-Service
website: https://wasabil.com/
---
