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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Tenet Industries Agentic Access
  operation_count: 32
  slug: tenet-industries-agentic-access
  summary_line: 32 operations · 18 acting
api_count: 1
apis:
- baseURL: https://tenetindustries.com/api/v0
  baseurl_source: declared
  description: 'REST API for ordering PCB assembly from Tenet: create and manage orders, upload and map BOMs, choose sourcing lines, attach Gerber and pick-and-place files, render boards, pay, and track purchases and'
  name: TenetOS API
  slug: tenetos-api
- description: Hosted remote MCP server (OAuth) that lets agents such as Claude Code and Codex search and edit PCB orders and BOMs, pick sourcing lines, upload board files, search stock and manage shipping addresses
  name: Tenet MCP Server
  slug: tenet-mcp
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/tenet-industries/agentic-access/tenet-industries-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tenet-industries-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tenet-industries/rules/tenet-industries-rules.yml
  title: ''
  type: Spectral
  url: rules/tenet-industries-rules.yml
- group: design
  href: https://artifacts.apis.io/tenet-industries/json-ld/tenet-industries-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tenet-industries-context.jsonld
- group: design
  href: https://artifacts.apis.io/tenet-industries/vocabulary/tenet-industries-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tenet-industries-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tenet-industries/data-model/tenet-industries-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tenet-industries-data-model.yml
- group: auth
  href: https://artifacts.apis.io/tenet-industries/authentication/tenet-industries-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tenet-industries-authentication.yml
- group: design
  href: https://artifacts.apis.io/tenet-industries/conformance/tenet-industries-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tenet-industries-conformance.yml
- group: build
  href: https://artifacts.apis.io/tenet-industries/mcp/tenet-industries-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tenet-industries-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tenet-industries/well-known/tenet-industries-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tenet-industries-well-known.yml
- group: other
  href: https://artifacts.apis.io/tenet-industries/hosts/tenet-industries-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tenet-industries-hosts.yml
- group: build
  href: https://artifacts.apis.io/tenet-industries/integrations/tenet-industries-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tenet-industries-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tenet-industries/vendors/tenet-industries-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tenet-industries-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tenet-industries/security/tenet-industries-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenet-industries-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tenetindustries.com
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/tenet-industries
- group: other
  title: ''
  type: X
  url: https://x.com/industriestenet
- group: other
  title: ''
  type: CompanyProfile
  url: https://www.ycombinator.com/companies/tenet-industries
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tenetindustries.com/agents
- group: docs
  title: ''
  type: Documentation
  url: https://tenetindustries.com/agents/api
- group: company
  title: ''
  type: Partners
  url: https://tenetindustries.com/partners
- group: company
  title: ''
  type: Careers
  url: https://tenetindustries.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tenetindustries.com/privacy
created: '2026-07-17'
description: 'Tenet Industries is a Y Combinator (Spring 2026) startup building an AI-automated factory in Munich for electronics manufacturing services: instant-quote, fast-turnaround PCB assembly (PCBA) made in Europe. Founded in 2026 by Emil Falk (CEO), Fabian Andersson (CTO) and Hugo Frisk, it exposes its TenetOS ordering platform to developers and agents through a REST API at https://tenetindustries.com/api/v0 (API-key authenticated, with a published OpenAPI 3.1 document) and a hosted OAuth-protected MCP server at https://tenetindustries.com/mcp, covering PCB orders, BOM upload and sourcing line selection, Gerber and pick-and-place files, stock, shipping addresses, payment and tracking. Component sourcing partners include Digi-Key, Mouser, Farnell and LCSC.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tenet-industries.png
json_schemas:
- name: LineRequest
  property_count: 6
  slug: tenet-industries-line-request
- name: Order
  property_count: 43
  slug: tenet-industries-order
- name: Orders
  property_count: 7
  slug: tenet-industries-orders
- name: Row
  property_count: 14
  slug: tenet-industries-row
- name: Stock
  property_count: 9
  slug: tenet-industries-stock
- name: TenetShipping
  property_count: 6
  slug: tenet-industries-tenet-shipping
jsonld:
- class_count: 37
  name: Tenet Industries Context
  property_count: 171
  slug: tenet-industries-context
layout: provider
mcp_servers:
- description: Tenet's hosted remote MCP server for PCB assembly ordering - search and edit PCB orders and BOMs, choose sourcing lines, upload board files, search free stock, manage shipping addresses and report bug
  name: Tenet Industries MCP server
  slug: tenet-industries-mcp-server
modified: '2026-12-03'
name: Tenet Industries
nav: Providers
network: true
overview: 'Tenet Industries publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including TenetOS API, and 1 more. Tagged areas include Company, PCB Assembly, Electronics Manufacturing, Hardware, and Manufacturing.


  The Tenet Industries catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tenet Industries'' developer surface includes authentication, documentation, and 20 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Tenet Industries API Rules
  rule_count: 49
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 6
  slug: tenet-industries-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.52
  coverage:
    artifact_dirs: 18
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 67.1
    developer_ergonomics: 30.2
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 33.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tenet-industries/tenet-industries-2026-09-02T163054.png
security:
- kind: authentication
  name: Tenet Industries Authentication
  slug: tenet-industries-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tenet Industries Domain Security
  slug: tenet-industries-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tenet-industries
tags:
- Company
- PCB Assembly
- Electronics Manufacturing
- Hardware
- Manufacturing
- Automation
- MCP
- Y Combinator
- Germany
website: https://tenetindustries.com
---
