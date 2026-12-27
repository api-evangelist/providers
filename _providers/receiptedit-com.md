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
    idempotency: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Invoice API provides JSON input to generate PDF/PNG invoices, quotes, estimates, and supports EU e‑invoices validation and US sales‑tax calculations.
  name: Invoice API
  slug: invoice-api
- baseURL: https://receiptedit.com
  baseurl_source: declared
  description: ReceiptEdit API API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: ReceiptEdit API API
  slug: receiptedit-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/receiptedit-com/plans/receiptedit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/receiptedit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/receiptedit-com/rules/receiptedit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/receiptedit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/receiptedit-com/json-ld/receiptedit-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/receiptedit-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/receiptedit-com/vocabulary/receiptedit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/receiptedit-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/receiptedit-com/data-model/receiptedit-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/receiptedit-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/receiptedit-com/conventions/receiptedit-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/receiptedit-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/receiptedit-com/conventions/receiptedit-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/receiptedit-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/receiptedit-com/conformance/receiptedit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/receiptedit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/receiptedit-com/llms/receiptedit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/receiptedit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/receiptedit-com/mcp/receiptedit-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/receiptedit-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/receiptedit-com/well-known/receiptedit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/receiptedit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/receiptedit-com/hosts/receiptedit-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/receiptedit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/receiptedit-com/vendors/receiptedit-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/receiptedit-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/receiptedit-com/packages/receiptedit-com-packages.yml
  title: ''
  type: SDKs
  url: packages/receiptedit-com-packages.yml
- group: build
  href: https://artifacts.apis.io/receiptedit-com/packages/receiptedit-com-packages.yml
  title: ''
  type: Packages
  url: packages/receiptedit-com-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/receiptedit
- group: auth
  href: https://artifacts.apis.io/receiptedit-com/security/receiptedit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/receiptedit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://receiptedit.com
- group: docs
  title: ''
  type: Documentation
  url: https://receiptedit.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://receiptedit.com/developers/invoice-api
- group: start
  title: ''
  type: GettingStarted
  url: https://receiptedit.com/developers/invoice-api#overview
- group: operate
  title: ''
  type: Support
  url: https://receiptedit.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://receiptedit.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://receiptedit.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://receiptedit.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://receiptedit.com/privacy-policy
coverage:
  checked: '2026-12-22'
  detail: Documentation is a JavaScript‑rendered SPA with no publicly accessible OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://receiptedit.com/developers/invoice-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: ReceiptEdit provides a free online receipt generator and editor, offering hundreds of customizable receipt templates. It also offers an Invoice API that accepts JSON and returns PDF or PNG invoices, quotes, estimates, proforma invoices, credit notes, purchase orders, and packing slips, handling discounts, taxes (VAT, GST, US sales tax) in multiple languages. The platform includes an MCP server and an E‑Invoice validator for EU e‑invoices, as well as sales‑tax APIs for US states. Documentation, pricing, and developer resources are publicly available.
image: https://receiptedit.com/og-image.png
json_schemas:
- name: GetApiV1SalesTaxResponse
  property_count: 24
  slug: receiptedit-com-get-api-v1-sales-tax-response
- name: GetApiV1SalesTaxZipZipidResponse
  property_count: 12
  slug: receiptedit-com-get-api-v1-sales-tax-zip-zipid-response
- name: PostApiV1InvoicesResponse
  property_count: 10
  slug: receiptedit-com-post-api-v1-invoices-response
- name: PostApiV1ReceiptsRequest
  property_count: 6
  slug: receiptedit-com-post-api-v1-receipts-request
- name: PostApiV1ReceiptsTotalsRequest
  property_count: 27
  slug: receiptedit-com-post-api-v1-receipts-totals-request
- name: PostApiV1ReceiptsTotalsResponse
  property_count: 3
  slug: receiptedit-com-post-api-v1-receipts-totals-response
jsonld:
- class_count: 12
  name: Receiptedit Com Context
  property_count: 64
  slug: receiptedit-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at receiptedit.com.
  name: ReceiptEdit API MCP Server
  slug: receiptedit-com-mcp-yml
modified: '2026-12-22'
name: ReceiptEdit API
nav: Providers
network: true
overview: 'ReceiptEdit API is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include receipt generator, receipt editor, PDF download, and Online Tool.


  The ReceiptEdit API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ReceiptEdit API''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: ReceiptEdit API Plans Pricing
  plan_count: 3
  slug: receiptedit-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: ReceiptEdit API API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 2
  slug: receiptedit-com-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 36.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.59
  coverage:
    artifact_dirs: 18
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 58.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ReceiptEdit API Domain Security
  slug: receiptedit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: receiptedit-com
tags:
- receipt generator
- receipt editor
- PDF download
- Online Tool
website: https://receiptedit.com
---
