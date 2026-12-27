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
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 26.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.zobrx.com
  baseurl_source: declared
  description: Zobrx API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: Zobrx API
  slug: zobrx-com-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/zobrx-com/plans/zobrx-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zobrx-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zobrx-com/rules/zobrx-com-rules.yml
  title: ''
  type: Spectral
  url: rules/zobrx-com-rules.yml
- group: design
  href: https://artifacts.apis.io/zobrx-com/json-ld/zobrx-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zobrx-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/zobrx-com/vocabulary/zobrx-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zobrx-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zobrx-com/data-model/zobrx-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zobrx-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.zobrx.com/security
- group: auth
  href: https://artifacts.apis.io/zobrx-com/security/zobrx-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/zobrx-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/zobrx-com/conformance/zobrx-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zobrx-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zobrx-com/llms/zobrx-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zobrx-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/zobrx-com/mcp/zobrx-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zobrx-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zobrx-com/well-known/zobrx-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zobrx-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/zobrx-com/well-known/zobrx-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zobrx-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zobrx-com/hosts/zobrx-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zobrx-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zobrx-com/vendors/zobrx-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zobrx-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.zobrx.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.zobrx.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.zobrx.com/blog
- group: auth
  href: https://artifacts.apis.io/zobrx-com/security/zobrx-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zobrx-com-trust-center.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zobrx.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.zobrx.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zobrx.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.zobrx.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zobrx.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zobrx.com/privacy
- group: auth
  href: https://artifacts.apis.io/zobrx-com/security/zobrx-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zobrx-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zobrx-com/security/zobrx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zobrx-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zobrx.com/
coverage:
  checked: '2026-11-29'
  detail: Developer docs page is a JavaScript‑rendered SPA with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.zobrx.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Zobrx provides real‑time ecommerce marketplace data accessible via conversational AI assistants like Claude and ChatGPT. Users can query live business metrics such as brand scores, out‑of‑stock SKUs, and settlement details without building dashboards. The platform offers a 14‑day free trial with no credit‑card required, positioning itself as the first marketing platform with a native MCP integration.
image: https://www.zobrx.com/opengraph-image?cb344d81a97b9967
json_schemas:
- name: GetApiV1VendorPurchaseOrdersPonumberResponse
  property_count: 11
  slug: zobrx-com-get-api-v1-vendor-purchase-orders-ponumber-response
- name: GetApiV1VendorPurchaseOrdersResponse
  property_count: 11
  slug: zobrx-com-get-api-v1-vendor-purchase-orders-response
- name: GetVendorPurchaseOrdersPonumberResponse
  property_count: 11
  slug: zobrx-com-get-vendor-purchase-orders-ponumber-response
- name: PostApiV1VendorInvoicesRequest
  property_count: 4
  slug: zobrx-com-post-api-v1-vendor-invoices-request
- name: PostV1VendorInventoryRequest
  property_count: 3
  slug: zobrx-com-post-v1-vendor-inventory-request
- name: PostV1VendorInvoicesRequest
  property_count: 7
  slug: zobrx-com-post-v1-vendor-invoices-request
jsonld:
- class_count: 8
  name: Zobrx Com Context
  property_count: 25
  slug: zobrx-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.zobrx.com.
  name: Zobrx MCP Server
  slug: zobrx-com-mcp-yml
modified: '2026-11-29'
name: Zobrx
nav: Providers
network: true
overview: 'Zobrx is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Marketplace, Real-Time Data, Conversational AI, and MCP.


  The Zobrx catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zobrx''s developer surface includes engineering blog, documentation, pricing, support, and 23 more developer resources.'
plans:
- name: Zobrx Plans Pricing
  plan_count: 6
  slug: zobrx-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Zobrx API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: zobrx-com-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 17.9
      score: 27.8
      weight: 0.15
    base: 39.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.28
  coverage:
    artifact_dirs: 18
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 25.6
    discoverability: 86.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zobrx Domain Security
  slug: zobrx-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Zobrx Vulnerability Disclosure
  slug: zobrx-com-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Zobrx Trust Center
  slug: zobrx-com-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: zobrx-com
tags:
- E-Commerce
- Marketplace
- Real-Time Data
- Conversational AI
- MCP
website: https://zobrx.com/
---
