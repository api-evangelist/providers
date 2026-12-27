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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Invoice Table Agentic Access
  operation_count: 6
  slug: invoicetable-app-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://invoicetable.app
  baseurl_source: declared
  description: The Checkout API from Invoice Table — 1 operation(s) for checkout.
  name: Invoice Table Checkout API
  slug: invoicetable-app-checkout-api
- baseURL: https://invoicetable.app
  baseurl_source: declared
  description: The Checkout Links API from Invoice Table — 1 operation(s) for checkout links.
  name: Invoice Table Checkout Links API
  slug: invoicetable-app-checkout-links-api
- baseURL: https://invoicetable.app
  baseurl_source: declared
  description: The Entitlement API from Invoice Table — 1 operation(s) for entitlement.
  name: Invoice Table Entitlement API
  slug: invoicetable-app-entitlement-api
- baseURL: https://invoicetable.app
  baseurl_source: declared
  description: The Mcp API from Invoice Table — 1 operation(s) for mcp.
  name: Invoice Table MCP API
  slug: invoicetable-app-mcp-api
- baseURL: https://invoicetable.app
  baseurl_source: declared
  description: The Support API from Invoice Table — 1 operation(s) for support.
  name: Invoice Table Support API
  slug: invoicetable-app-support-api
- baseURL: https://invoicetable.app
  baseurl_source: declared
  description: The Usage API from Invoice Table — 1 operation(s) for usage.
  name: Invoice Table Usage API
  slug: invoicetable-app-usage-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/invoicetable-app/capabilities/invoicetable-app-capability-edges.yml
  title: Invoice Table Business Capability Map
  type: CapabilityMap
  url: capabilities/invoicetable-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/invoicetable-app/agentic-access/invoicetable-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/invoicetable-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/invoicetable-app/plans/invoicetable-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invoicetable-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/invoicetable-app/rules/invoicetable-app-rules.yml
  title: ''
  type: Spectral
  url: rules/invoicetable-app-rules.yml
- group: design
  href: https://artifacts.apis.io/invoicetable-app/json-ld/invoicetable-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/invoicetable-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/invoicetable-app/vocabulary/invoicetable-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/invoicetable-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/invoicetable-app/data-model/invoicetable-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/invoicetable-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/invoicetable-app/errors/invoicetable-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/invoicetable-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/invoicetable-app/conformance/invoicetable-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/invoicetable-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/invoicetable-app/llms/invoicetable-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invoicetable-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/invoicetable-app/mcp/invoicetable-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/invoicetable-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/invoicetable-app/hosts/invoicetable-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/invoicetable-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/invoicetable-app/vendors/invoicetable-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/invoicetable-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://invoicetable.app/terms
- group: operate
  title: ''
  type: Support
  url: https://invoicetable.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://invoicetable.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://invoicetable.app/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://invoicetable.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://invoicetable.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/invoicetable-app/security/invoicetable-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invoicetable-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://invoicetable.app/
created: '2026-11-12'
description: Invoice Table is a web‑based tool published by AI Discovery Group that lets independent bookkeepers and small firms convert invoice PDFs, images or text files into structured tables, review and correct data, and export the results as Excel, CSV or JSON. The service runs entirely in the browser, keeping source files local and never posting data to external accounting systems. It offers a free tier for up to five documents per batch and paid plans for higher volumes, providing checks for dates, duplicates, currency limits and arithmetic consistency.
image: https://invoicetable.app/og-image.png
json_schemas:
- name: CheckoutLinks
  property_count: 4
  slug: invoicetable-app-checkout-links
- name: Entitlement
  property_count: 5
  slug: invoicetable-app-entitlement
- name: JsonRpcRequest
  property_count: 4
  slug: invoicetable-app-json-rpc-request
- name: SupportRequest
  property_count: 7
  slug: invoicetable-app-support-request
jsonld:
- class_count: 5
  name: Invoicetable App Context
  property_count: 23
  slug: invoicetable-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at invoicetable.app.
  name: Invoice Table MCP Server
  slug: invoicetable-app-mcp-yml
modified: '2026-11-12'
name: Invoice Table
nav: Providers
network: true
overview: 'Invoice Table publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Checkout API, Checkout Links API, Entitlement API, and 3 more. Tagged areas include Finance, Bookkeeping, Invoices, Data Extraction, and Software-as-a-Service.


  The Invoice Table catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Invoice Table''s developer surface includes support, pricing, documentation, API reference, and 17 more developer resources.'
plans:
- name: Invoice Table Plans Pricing
  plan_count: 3
  slug: invoicetable-app-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Invoice Table API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: invoicetable-app-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.19
  coverage:
    artifact_dirs: 21
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 59.3
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/invoicetable-app/invoicetable-app-2026-12-08T221124.png
security:
- kind: domain-security
  name: Invoice Table Domain Security
  slug: invoicetable-app-domain-security
  summary_line: TLSv1.3
slug: invoicetable-app
tags:
- Finance
- Bookkeeping
- Invoices
- Data Extraction
- Software-as-a-Service
- Company
website: https://invoicetable.app/
---
