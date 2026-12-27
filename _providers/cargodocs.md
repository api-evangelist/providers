---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: CargoDocs Agentic Access
  operation_count: 12
  slug: cargodocs-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 3
apis:
- baseURL: https://api.essdocs.com
  baseurl_source: declared
  description: Common API endpoints shared across partner operations
  name: CargoDocs Common API
  slug: cargodocs-common-api
- baseURL: https://api.essdocs.com
  baseurl_source: declared
  description: Endpoints for retrieving and downloading documents
  name: CargoDocs Documents API
  slug: cargodocs-documents-api
- baseURL: https://api.essdocs.com
  baseurl_source: declared
  description: Partner Exchange API endpoints for customer and employee data
  name: CargoDocs Exchange API
  slug: cargodocs-exchange-api
- baseURL: https://api.essdocs.com
  baseurl_source: declared
  description: Endpoints for importing shipment data to create documents
  name: CargoDocs Import API
  slug: cargodocs-import-api
- baseURL: https://api.essdocs.com
  baseurl_source: declared
  description: Endpoints for drafting, issuing, and re-issuing electronic bills of lading
  name: CargoDocs Issuance API
  slug: cargodocs-issuance-api
- baseURL: https://api.essdocs.com
  baseurl_source: declared
  description: Endpoints for receiving surrendered electronic bills of lading
  name: CargoDocs Surrender API
  slug: cargodocs-surrender-api
- baseURL: https://api.essdocs.com
  baseurl_source: declared
  description: Endpoints for finding and managing transactions
  name: CargoDocs Transactions API
  slug: cargodocs-transactions-api
artifact_total: 30
collections:
- collection_type: open
  name: CargoDocs Customer Data/Docs Common API
  slug: open-cargodocs-common-api
- collection_type: open
  name: CargoDocs Customer Data/Docs API
  slug: open-cargodocs-customer
- collection_type: open
  name: CargoDocs Customer Data/Docs Common Documents API
  slug: open-cargodocs-documents-api
- collection_type: open
  name: CargoDocs Customer Data/Docs Common Exchange API
  slug: open-cargodocs-exchange-api
- collection_type: open
  name: CargoDocs Customer Data/Docs Common Import API
  slug: open-cargodocs-import-api
- collection_type: open
  name: CargoDocs Customer Data/Docs Common Issuance API
  slug: open-cargodocs-issuance-api
- collection_type: open
  name: CargoDocs Issuer API
  slug: open-cargodocs-issuer
- collection_type: open
  name: CargoDocs Partner API
  slug: open-cargodocs-partner
- collection_type: open
  name: CargoDocs Customer Data/Docs Common Surrender API
  slug: open-cargodocs-surrender-api
- collection_type: open
  name: CargoDocs Customer Data/Docs Common Transactions API
  slug: open-cargodocs-transactions-api
common:
- group: commercial
  href: https://artifacts.apis.io/cargodocs/plans/cargodocs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cargodocs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cargodocs/rate-limits/cargodocs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cargodocs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cargodocs/finops/cargodocs-finops.yml
  title: ''
  type: FinOps
  url: finops/cargodocs-finops.yml
- group: other
  href: https://artifacts.apis.io/cargodocs/capabilities/cargodocs-capability-edges.yml
  title: CargoDocs Business Capability Map
  type: CapabilityMap
  url: capabilities/cargodocs-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cargodocs/agentic-access/cargodocs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cargodocs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cargodocs/security/cargodocs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cargodocs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cargodocs/authentication/cargodocs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cargodocs-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.essdocs.com/
- group: other
  title: ''
  type: Product
  url: https://www.essdocs.com/cargodocs
- group: design
  href: https://artifacts.apis.io/cargodocs/json-ld/cargodocs-context.jsonld
  title: CargoDocs JSON-LD Context
  type: JSONLDContext
  url: json-ld/cargodocs-context.jsonld
- group: docs
  title: ''
  type: Partner Docs
  url: https://cargodocs-partner.readme.io/
- group: docs
  title: ''
  type: Issuer Docs
  url: https://cargodocs-issuer.readme.io/
- group: docs
  title: ''
  type: Customer Docs
  url: https://cargodocs-customer.readme.io/
- group: company
  title: ''
  type: Blog
  url: https://www.essdocs.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://www.essdocs.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.essdocs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.essdocs.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/essdocs
created: '2025-01-08'
description: CargoDocs, operated by EssDocs, is a digital trade documentation platform that eliminates paper-based shipping documents by letting carriers, shippers, banks, and partner platforms issue, sign, transfer, and surrender original electronic bills of lading (eBoL), sea waybills (SWB), warehouse warrants (eWW), and supporting trade documents. CargoDocs DocEx is used by container lines, NVOCCs, bulk/tanker carriers, commodity shippers, and trade finance banks to move documents in minutes rather than days while retaining negotiability and legal effect. Developers interact with CargoDocs through three OpenAPI-described REST APIs hosted on ReadMe - the Partner API (embed DocEx in third-party platforms), the Issuer API (carrier/NVOCC issuance and amendments), and the Customer Data/Docs API (exporter drafting and back-office integration).
finops:
- has_sources: true
  method: generated
  name: CargoDocs Finops
  primary_unit: ''
  service_category: Trade Documentation Platform
  slug: cargodocs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cargodocs.png
json_schemas:
- name: CargoDocs Bill of Lading
  property_count: 10
  slug: cargodocs-bill-of-lading
- name: CargoDocs Counterparty
  property_count: 2
  slug: cargodocs-counterparty
- name: CargoDocs Customer
  property_count: 2
  slug: cargodocs-customer
- name: CargoDocs Document
  property_count: 4
  slug: cargodocs-document
- name: CargoDocs Transaction
  property_count: 4
  slug: cargodocs-transaction
jsonld:
- class_count: 0
  name: Cargodocs Context
  property_count: 5
  slug: cargodocs-context
layout: provider
modified: '2026-05-19'
name: CargoDocs
nav: Providers
network: true
overview: 'CargoDocs publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Common API, Documents API, Exchange API, and 4 more. Tagged areas include Bills of Lading, eBoL, Ess Docs, MLETR, and Shipping.


  The CargoDocs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CargoDocs'' developer surface includes authentication, engineering blog, and 16 more developer resources.'
plans:
- name: CargoDocs Plans Pricing
  plan_count: 1
  slug: cargodocs-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: CargoDocs Rate Limits
  slug: cargodocs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CargoDocs — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cargodocs-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.01
  coverage:
    artifact_dirs: 16
    catalog_earned: 61.3
    catalog_earned_first_party: 0.0
    catalog_gap: 53.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 68.7
    developer_ergonomics: 34.9
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 33.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cargodocs/cargodocs-2026-08-17T123110.png
security:
- kind: authentication
  name: CargoDocs Authentication
  slug: cargodocs-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CargoDocs Domain Security
  slug: cargodocs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cargodocs
tags:
- Bills of Lading
- eBoL
- Ess Docs
- MLETR
- Shipping
- Supply Chain
- Trade
- Trade Finance
- Warehouse Warrants
website: https://www.essdocs.com/
---
