---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Propel Software (Propel PLM) Agentic Access
  operation_count: 33
  slug: propelplm-agentic-access
  summary_line: 33 operations · 9 acting
api_count: 10
apis:
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The assets API from Propel Software (Propel PLM) — 1 operation(s) for assets.
  name: Propel Software (Propel PLM) assets API
  phrasing_intents:
  - id: getAssetInfo
    intent: Get a digital asset's info
    question: What is the URL of a product image asset?
  phrasing_ops: 1
  slug: propelplm-assets-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The Attachment API from Propel Software (Propel PLM) — 2 operation(s) for attachment.
  name: Propel Software (Propel PLM) Attachment API
  phrasing_intents:
  - id: uploadAttachment
    intent: Upload an attachment to an item
    question: How do I attach a file to an item in Propel PLM?
  - id: attachmentGet
    intent: Get attachment information for an item
    question: What attachments are attached to an item?
  phrasing_ops: 2
  slug: propelplm-attachment-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The Bill of Material API from Propel Software (Propel PLM) — 1 operation(s) for bill of material.
  name: Propel Software (Propel PLM) Bill of Material API
  phrasing_intents:
  - id: getBom
    intent: Get the bill of materials for an item
    question: What parts make up a given item's assembly?
  phrasing_ops: 1
  slug: propelplm-bill-of-material-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The BOM API from Propel Software (Propel PLM) — 2 operation(s) for bom.
  name: Propel Software (Propel PLM) BOM API
  phrasing_intents:
  - id: getBom
    intent: Get a bill of materials
    question: What does the bill of materials look like for a given item?
  - id: updateBom
    intent: Update a bill of materials
    question: How do I change the BOM for an item?
  phrasing_ops: 2
  slug: propelplm-bom-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The categories API from Propel Software (Propel PLM) — 3 operation(s) for categories.
  name: Propel Software (Propel PLM) categories API
  phrasing_intents:
  - id: getAllCategroies
    intent: List all product categories
    question: What product categories are available in the PIM?
  - id: getCategoryInfo
    intent: Get a product category
    question: How do I look up one product category by ID?
  - id: getCategorySProducts
    intent: List a category's products
    question: Which products belong to a given category?
  phrasing_ops: 3
  slug: propelplm-categories-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The change API from Propel Software (Propel PLM) — 3 operation(s) for change.
  name: Propel Software (Propel PLM) Change API
  phrasing_intents:
  - id: changePut
    intent: Update a change order
    question: How do I add affected items to an existing change order?
  - id: getChangeOrder
    intent: Get a change order with its affected items
    question: How do I get the affected items and BOMs on a change order?
  - id: createChange
    intent: Create a change order
    question: How do I create a new change order?
  - id: getChangeByItemNumber
    intent: Find the change affecting an item
    question: Which change order affects a given item number?
  phrasing_ops: 4
  slug: propelplm-change-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The channels API from Propel Software (Propel PLM) — 3 operation(s) for channels.
  name: Propel Software (Propel PLM) Channels API
  phrasing_intents:
  - id: getAllChannels
    intent: List all channels
    question: Which channels are configured for my PIM?
  - id: getChannelInfo
    intent: Get a channel's settings
    question: What are the settings of one channel?
  - id: getChannelSProducts
    intent: List a channel's published products
    question: Which products are published to a given channel?
  phrasing_ops: 3
  slug: propelplm-channels-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The Configuration API from Propel Software (Propel PLM) — 1 operation(s) for configuration.
  name: Propel Software (Propel PLM) Configuration API
  phrasing_intents:
  - id: postConfiguration
    intent: Save a configuration setting
    question: How do I set a configuration value for my app?
  phrasing_ops: 1
  slug: propelplm-configuration-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The Item API from Propel Software (Propel PLM) — 2 operation(s) for item.
  name: Propel Software (Propel PLM) Item API
  phrasing_intents:
  - id: getItem
    intent: Get a product item
    question: What are the details of a product item?
  - id: updateItem
    intent: Update a product item
    question: How do I change an existing product item?
  - id: createItem
    intent: Create a product item
    question: How do I add a new product item?
  phrasing_ops: 3
  slug: propelplm-item-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The ManufacturerItem API from Propel Software (Propel PLM) — 1 operation(s) for manufactureritem.
  name: Propel Software (Propel PLM) ManufacturerItem API
  phrasing_intents:
  - id: postManufacturerItemByItemId
    intent: Create a manufacturer item
    question: How do I add a manufacturer item from a Salesforce item?
  phrasing_ops: 1
  slug: propelplm-manufactureritem-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The ManufacturerPart API from Propel Software (Propel PLM) — 2 operation(s) for manufacturerpart.
  name: Propel Software (Propel PLM) ManufacturerPart API
  phrasing_intents:
  - id: postManufacturerPart
    intent: Create a manufacturer part
    question: How do I add a new manufacturer part to Propel?
  - id: getManufacturerPartByMfrPartId
    intent: Get a manufacturer part
    question: How do I look up a manufacturer part by its ID?
  phrasing_ops: 2
  slug: propelplm-manufacturerpart-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The markup API from Propel Software (Propel PLM) — 1 operation(s) for markup.
  name: Propel Software (Propel PLM) Markup API
  phrasing_intents:
  - id: markupGet
    intent: Get markup changes on an item revision
    question: What has changed on an item revision compared with its latest released version?
  phrasing_ops: 1
  slug: propelplm-markup-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The products API from Propel Software (Propel PLM) — 5 operation(s) for products.
  name: Propel Software (Propel PLM) Products API
  phrasing_intents:
  - id: getProductInfo
    intent: Get a product's master information
    question: What are the master attributes of a product?
  - id: getProductVariantValue
    intent: Get a product's variant values
    question: What variant values does a product have?
  - id: getProductSAttributeAll
    intent: Get all attributes of a product
    question: Which attributes does a product have?
  - id: getProductSAttributeOne
    intent: Get one attribute of a product
    question: Can I fetch a single attribute value of a product?
  - id: getProductSAssets
    intent: Get a product's digital assets
    question: Where are the images and files attached to a product?
  phrasing_ops: 5
  slug: propelplm-products-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The variants API from Propel Software (Propel PLM) — 4 operation(s) for variants.
  name: Propel Software (Propel PLM) Variants API
  phrasing_intents:
  - id: getVariantValueInfo
    intent: Get a variant value
    question: What does a specific variant value contain?
  - id: getVariantValueSAttributeAll
    intent: List all attributes of a variant value
    question: Which attributes are defined on a variant value?
  - id: getVariantValueSAttributeOne
    intent: Get one attribute of a variant value
    question: Can I fetch a single attribute value on a variant value?
  - id: getVariantValueSAssets
    intent: List assets of a variant value
    question: What assets are attached to a variant value?
  phrasing_ops: 4
  slug: propelplm-variants-api
artifact_total: 42
asyncapis:
- description: ''
  name: Propelplm Events
  slug: propelplm-events
collections:
- collection_type: open
  name: Get Bom Assembly API
  slug: open-propelplm-assembly-api
- collection_type: open
  name: Get Bom Assembly assets API
  slug: open-propelplm-assets-api
- collection_type: open
  name: Get Bom Assembly Attachment API
  slug: open-propelplm-attachment-api
- collection_type: open
  name: Get Bom Assembly Bill of Material API
  slug: open-propelplm-bill-of-material-api
- collection_type: open
  name: Get Assembly BOM API
  slug: open-propelplm-bom-api
- collection_type: open
  name: Get Bom Assembly categories API
  slug: open-propelplm-categories-api
- collection_type: open
  name: Get Bom Assembly change API
  slug: open-propelplm-change-api
- collection_type: open
  name: Get Bom Assembly channels API
  slug: open-propelplm-channels-api
- collection_type: open
  name: Get Bom Assembly Configuration API
  slug: open-propelplm-configuration-api
- collection_type: open
  name: Get Bom Assembly Item API
  slug: open-propelplm-item-api
- collection_type: open
  name: Get Bom Assembly ManufacturerItem API
  slug: open-propelplm-manufactureritem-api
- collection_type: open
  name: Get Bom Assembly ManufacturerPart API
  slug: open-propelplm-manufacturerpart-api
- collection_type: open
  name: Get Bom Assembly markup API
  slug: open-propelplm-markup-api
- collection_type: open
  name: Get Bom Assembly products API
  slug: open-propelplm-products-api
- collection_type: open
  name: Get Bom Assembly variants API
  slug: open-propelplm-variants-api
common:
- group: commercial
  href: https://artifacts.apis.io/propelplm/plans/propelplm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/propelplm-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.propelsoftware.com/newsroom
- group: other
  href: https://artifacts.apis.io/propelplm/capabilities/propelplm-capability-edges.yml
  title: Propel Software (Propel PLM) Business Capability Map
  type: CapabilityMap
  url: capabilities/propelplm-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/propelplm/agentic-access/propelplm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/propelplm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/propelplm/security/propelplm-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/propelplm-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.propelsoftware.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.propelplm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.propelplm.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.propelplm.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.propelplm.com/docs/available-apis/
- group: auth
  href: https://artifacts.apis.io/propelplm/authentication/propelplm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/propelplm-authentication.yml
- group: auth
  href: https://artifacts.apis.io/propelplm/scopes/propelplm-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/propelplm-scopes.yml
- group: company
  title: ''
  type: Blog
  url: https://converged.propelsoftware.com/
- group: operate
  title: ''
  type: Support
  url: https://propelplm.my.site.com/helpcenter/s/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.propelsoftware.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.propelsoftware.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.propelsoftware.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/propelplm
- group: operate
  title: ''
  type: StatusPage
  url: https://status.propelsoftware.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.propelsoftware.com/trust
- group: build
  title: ''
  type: Postman
  url: https://api-docs.propelplm.com/
- group: build
  href: https://artifacts.apis.io/propelplm/packages/propelplm-packages.yml
  title: ''
  type: Packages
  url: packages/propelplm-packages.yml
- group: agent
  href: https://artifacts.apis.io/propelplm/well-known/propelplm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/propelplm-well-known.yml
- group: agent
  href: https://artifacts.apis.io/propelplm/mcp/propelplm-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/propelplm-mcp.yml
- group: agent
  href: https://artifacts.apis.io/propelplm/llms/propelplm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propelplm-llms.txt
- group: other
  href: https://artifacts.apis.io/propelplm/overlays/propelplm-core-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/propelplm-core-overlay.yaml
- group: design
  href: https://artifacts.apis.io/propelplm/conformance/propelplm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/propelplm-conformance.yml
- group: design
  href: https://artifacts.apis.io/propelplm/errors/propelplm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/propelplm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/propelplm/lifecycle/propelplm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/propelplm-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/propelplm/security/propelplm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propelplm-domain-security.yml
- group: design
  href: https://artifacts.apis.io/propelplm/conventions/propelplm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/propelplm-conventions.yml
- group: design
  href: https://artifacts.apis.io/propelplm/data-model/propelplm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/propelplm-data-model.yml
- group: operate
  href: https://artifacts.apis.io/propelplm/changelog/propelplm-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/propelplm-changelog.yml
- group: design
  href: https://artifacts.apis.io/propelplm/asyncapi/propelplm-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/propelplm-events.yml
- group: start
  href: https://artifacts.apis.io/propelplm/sandbox/propelplm-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/propelplm-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/propelplm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/propelplm/terms/propelplm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/propelplm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/propelplm/privacy/propelplm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/propelplm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/propelplm/compliance/propelplm-compliance.yml
  title: ''
  type: Attestations
  url: compliance/propelplm-compliance.yml
- group: other
  href: https://artifacts.apis.io/propelplm/eligibility/propelplm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/propelplm-eligibility.yml
created: '2026-07-17'
description: Propel Software is an AI-powered product data platform for manufacturers and product companies, unifying Product Lifecycle Management (PLM), Quality Management (QMS), and Product Information Management (PIM) on a single system of record built natively on the Salesforce Platform. Propel exposes a resource-based REST API (Salesforce Apex REST) for the core PLM objects — Items, Bills of Material, Changes/ECOs, and Attachments — plus a bulk Import API and a read-oriented PIM API for syndicating product, variant, category, channel, and digital-asset data to commerce and marketing channels. All API access is authenticated with Salesforce OAuth 2.0 bearer tokens and executes within the requesting user's permission scope. Propel is backed by Norwest Venture Partners.
finops:
- has_sources: true
  method: derived
  name: Propel Software (Propel PLM) Finops
  primary_unit: annual license fees
  service_category: ''
  slug: propelplm-finops
  template: false
image: https://www.propelsoftware.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Propel Software (Propel PLM)
nav: Providers
network: true
overview: 'Propel Software (Propel PLM) publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including assets API, Attachment API, Bill of Material API, and 11 more. Tagged areas include Company, PLM, Quality Management, Product Information Management, and Manufacturing.


  The Propel Software (Propel PLM) catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Propel Software (Propel PLM)''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, support, pricing, and 33 more developer resources.'
plans:
- name: Propel Software (Propel PLM) Plans Pricing
  plan_count: 3
  slug: propelplm-plans-pricing
- name: Propel Software (Propel PLM) Price Estimates
  plan_count: 0
  slug: propelplm-price-estimates
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Propel Software (Propel PLM) API Rules
  rule_count: 55
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 6
  slug: propelplm-rules
scopes:
- name: Propel Software (Propel PLM) Scopes
  scope_count: 4
  slug: propelplm-scopes
  summary_line: 4 scopes · implicit/authorizationCode
score:
  band: strong
  composite: 66.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 61.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.4
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 56.5
    developer_ergonomics: 69.2
    discoverability: 78.6
    operational_transparency: 40.5
  previous_composite: 66.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 35.7
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/propelplm/propelplm-2026-08-17T081348.png
security:
- kind: authentication
  name: Propel Software (Propel PLM) Authentication
  slug: propelplm-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Propel Software (Propel PLM) Domain Security
  slug: propelplm-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Propel Software (Propel PLM) Trust Center
  slug: propelplm-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR
skill_count: 3
skills:
- name: Create a Propel Item and build its BOM
  slug: propelplm-create-item-and-bom
  url: https://artifacts.apis.io/propelplm/skills/propelplm-create-item-and-bom.md
- name: Create and release a Propel Change (ECO)
  slug: propelplm-manage-change-order
  url: https://artifacts.apis.io/propelplm/skills/propelplm-manage-change-order.md
- name: Sync a product catalog from Propel PIM
  slug: propelplm-sync-pim-catalog
  url: https://artifacts.apis.io/propelplm/skills/propelplm-sync-pim-catalog.md
slug: propelplm
tags:
- Company
- PLM
- Quality Management
- Product Information Management
- Manufacturing
- Salesforce
- Bill of Materials
- Change Management
website: https://www.propelsoftware.com
---
