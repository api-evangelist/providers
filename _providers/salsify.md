---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Salsify Agentic Access
  operation_count: 43
  slug: salsify-agentic-access
  summary_line: 43 operations · 33 acting
api_count: 3
apis:
- description: Early-access public GraphQL API for operating on Salsify accounts, organizations, configuration manifests and organization provisioning requests. Authenticated with a bearer API token; introspection r
  name: Salsify GraphQL API
  slug: graphql
- description: First-party remote Model Context Protocol server hosted by Salsify at app.salsify.com/mcp. Streamable HTTP transport, protected by OAuth 2.1 with RFC 9728 protected-resource metadata pointing at the a
  name: Salsify MCP Server
  slug: mcp
- baseURL: https://app.salsify.com/api/v1/orgs
  baseurl_source: declared
  description: The Digital Assets API from Salsify — 5 operation(s) for digital assets.
  name: Salsify Digital Assets API
  phrasing_intents:
  - id: get-digital-asset
    intent: Get one digital asset's metadata
    question: How do I read the metadata of a single digital asset?
  - id: bulk-read-digital-assets
    intent: List digital assets in bulk
    question: How do I list all digital assets in an organization?
  - id: delete-multiple-digital-assets
    intent: Delete several digital assets at once
    question: How do I bulk delete digital assets?
  - id: add-multiple-digital-assets
    intent: Create several digital assets at once
    question: How do I bulk create digital assets from URLs?
  - id: update-multiple-digital-assets
    intent: Update several digital assets at once
    question: How do I update multiple digital assets in one request?
  - id: update-digital-asset-metadata
    intent: Update an asset's source URL
    question: How do I change the source URL of an existing digital asset?
  - id: create-a-digital-asset-metadata
    intent: Create a digital asset from a URL
    question: How do I create a digital asset from a public image URL?
  - id: bulk-upsert-digital-assets
    intent: Upsert many digital assets in one call
    question: How do I create or replace many digital assets in one request?
  phrasing_ops: 8
  slug: salsify-digital-assets-api
- baseURL: https://app.salsify.com/api/orgs
  baseurl_source: contract
  description: The Export Runs API from Salsify — 2 operation(s) for export runs.
  name: Salsify Export Runs API
  phrasing_intents:
  - id: start-export-run
    intent: Start an export run
    question: How do I export all products from my Salsify org?
  - id: get-export-status
    intent: Check an export run's status
    question: Has my export run finished?
  phrasing_ops: 2
  slug: salsify-export-runs-api
- baseURL: https://app.salsify.com/api/orgs
  baseurl_source: contract
  description: The Imports API from Salsify — 5 operation(s) for imports.
  name: Salsify Imports API
  phrasing_intents:
  - id: create-a-mount-point
    intent: Create a mount point for file imports
    question: How do I mount a file location so Salsify can pull product data from it?
  - id: creating-a-json-import-from-a-mount-point
    intent: Create a JSON import from a mount point
    question: Can I create a JSON import that pulls data from a mount point?
  - id: starting-an-import-run
    intent: Start an import run
    question: How do I kick off an import run for an import?
  - id: updating-an-import-to-point-at-a-new-mount-point
    intent: Point an import at a different mount point
    question: Can I change which mount point an import pulls from?
  - id: getting-the-status-of-an-import-run
    intent: Check the status of an import run
    question: Has my import run finished, and did it succeed?
  phrasing_ops: 5
  slug: salsify-imports-api
- baseURL: https://app.salsify.com/api/v1/orgs
  baseurl_source: declared
  description: The Lists API from Salsify — 1 operation(s) for lists.
  name: Salsify Lists API
  phrasing_intents:
  - id: add-list-members
    intent: Add products to a list
    question: How do I add products to a list?
  - id: add-list-members-1
    intent: Remove products from a list
    question: How do I remove products from a list?
  phrasing_ops: 2
  slug: salsify-lists-api
- baseURL: https://app.salsify.com/api/v1/orgs
  baseurl_source: declared
  description: The <org ID> API from Salsify — 1 operation(s) for <org id>.
  name: Salsify <org ID> API
  phrasing_intents:
  - id: refresh-digital-assets
    intent: Refresh digital assets
    question: How do I refresh digital assets for an organization?
  phrasing_ops: 1
  slug: salsify-org-id-api
- baseURL: https://app.salsify.com/api/v1/orgs
  baseurl_source: declared
  description: The Products API from Salsify — 5 operation(s) for products.
  name: Salsify Products API
  phrasing_intents:
  - id: read-product-record
    intent: Get one product record
    question: How do I fetch a single product record by its ID?
  - id: bulk-read-products
    intent: List products in bulk
    question: How do I pull a batch of products from my catalog?
  - id: bulk-delete-products
    intent: Delete many products at once
    question: How do I delete a batch of products in one request?
  - id: bulk-create-products
    intent: Create many products at once
    question: How do I create a batch of new products in one call?
  - id: bulk-update-products
    intent: Update many products at once
    question: How do I update several products in one request?
  - id: update-product
    intent: Update a product
    question: How do I change the properties of one product?
  - id: delete-product
    intent: Delete a product
    question: How do I delete one product from my catalog?
  - id: add-a-product
    intent: Create a product
    question: How do I create a new product in my catalog?
  phrasing_ops: 9
  slug: salsify-products-api
- baseURL: https://app.salsify.com/api/v1/orgs
  baseurl_source: declared
  description: The Properties API from Salsify — 4 operation(s) for properties.
  name: Salsify Properties API
  phrasing_intents:
  - id: read-property
    intent: Get a property definition
    question: What does a particular property represent in my product catalog?
  - id: bulk-create-new-properties
    intent: Create new properties in bulk
    question: How do I add several new properties to my catalog at once?
  - id: bulk-delete-properties
    intent: Delete properties in bulk
    question: Can I remove several properties from my organization in one request?
  - id: delete-property
    intent: Delete a property
    question: How do I remove a single property from my organization?
  - id: update-property
    intent: Update a property's metadata
    question: Can I change a property's metadata after it's created?
  - id: bulk-upsert-properties
    intent: Upsert properties in bulk
    question: How do I create properties that don't exist yet but update ones that do?
  phrasing_ops: 6
  slug: salsify-properties-api
- baseURL: https://app.salsify.com/api/v1/orgs
  baseurl_source: declared
  description: The Record Types API from Salsify — 1 operation(s) for record types.
  name: Salsify Record Types API
  phrasing_intents:
  - id: read-record-types
    intent: List record types
    question: What record types are available in my organization?
  phrasing_ops: 1
  slug: salsify-record-types-api
- baseURL: https://app.salsify.com/api/v1/orgs
  baseurl_source: declared
  description: The Records API from Salsify — 6 operation(s) for records.
  name: Salsify Records API
  phrasing_intents:
  - id: read-record
    intent: Read a Product Catalog record
    question: How do I get the catalog record with a given product id?
  - id: bulk-read-records
    intent: List product records
    question: Which products are in my catalog?
  - id: bulk-create-records
    intent: Create many product records
    question: How do I import a batch of new products?
  - id: bulk-update-records
    intent: Update many product records
    question: How do I update several product records in one request?
  - id: bulk-delete-records
    intent: Delete many product records
    question: How do I remove several products at once?
  - id: create-record
    intent: Create a product record
    question: How do I add a new product to the catalog?
  - id: update-record
    intent: Update a product record
    question: How do I change the properties of an existing product?
  - id: bulk-upsert-records
    intent: Upsert many product records
    question: How do I create new products and update existing ones in one call?
  phrasing_ops: 9
  slug: salsify-records-api
- baseURL: https://apis.supplierxm.salsify.com/rfp/public/
  baseurl_source: spec
  description: The Answers API from Alkemics — 1 operation(s) for answers.
  name: Alkemics Answers API
  slug: alkemics-answers-api
- baseURL: https://apis.supplierxm.salsify.com/public/v1/validation/rulesets/require
  baseurl_source: spec
  description: The Bulk Activate Scenarios API from Alkemics — 1 operation(s) for bulk activate scenarios.
  name: Alkemics Bulk Activate Scenarios API
  slug: alkemics-bulk-activate-scenarios-api
- baseURL: https://apis.supplierxm.salsify.com/rfp/public/
  baseurl_source: spec
  description: The Business Units API from Alkemics — 3 operation(s) for business units.
  name: Alkemics Business Units API
  slug: alkemics-business-units-api
- baseURL: https://apis.supplierxm.salsify.com/rfp/public/
  baseurl_source: spec
  description: The Events API from Alkemics — 1 operation(s) for events.
  name: Alkemics Events API
  slug: alkemics-events-api
- baseURL: https://apis.supplierxm.salsify.com/public/v1/products/requests
  baseurl_source: spec
  description: The Information Requests API from Alkemics — 1 operation(s) for information requests.
  name: Alkemics Information Requests API
  slug: alkemics-information-requests-api
- baseURL: https://apis.supplierxm.salsify.com/public/v1/products
  baseurl_source: spec
  description: The List API from Alkemics — 1 operation(s) for list.
  name: Alkemics List API
  slug: alkemics-list-api
- baseURL: https://apis.supplierxm.salsify.com/public/v1/validation/rulesets/requestable
  baseurl_source: spec
  description: The List Available Scenarios API from Alkemics — 1 operation(s) for list available scenarios.
  name: Alkemics List Available Scenarios API
  slug: alkemics-list-available-scenarios-api
- baseURL: https://apis.supplierxm.salsify.com/rfp/public/
  baseurl_source: spec
  description: The Messages API from Alkemics — 1 operation(s) for messages.
  name: Alkemics Messages API
  slug: alkemics-messages-api
- baseURL: https://apis.supplierxm.salsify.com/auth
  baseurl_source: spec
  description: The Organization API from Alkemics — 1 operation(s) for organization.
  name: Alkemics Organization API
  slug: alkemics-organization-api
- baseURL: https://apis.supplierxm.salsify.com/public/v1/products
  baseurl_source: spec
  description: The Product API from Alkemics — 1 operation(s) for product.
  name: Alkemics Product API
  slug: alkemics-product-api
- baseURL: https://apis.alkemics.com/core/v3/productsegments/hierarchy
  baseurl_source: spec
  description: The Product Segment API from Alkemics — 1 operation(s) for product segment.
  name: Alkemics Product Segment API
  slug: alkemics-product-segment-api
- baseURL: https://apis.supplierxm.salsify.com/public/v1/tariffs
  baseurl_source: spec
  description: The Products API from Alkemics — 1 operation(s) for products.
  name: Alkemics Products API
  slug: alkemics-products-api
- baseURL: https://apis.supplierxm.salsify.com/public/v1/tariffs
  baseurl_source: spec
  description: The Publish API from Alkemics — 1 operation(s) for publish.
  name: Alkemics Publish API
  slug: alkemics-publish-api
- baseURL: https://apis.supplierxm.salsify.com/field/documentation/v1/downloads/referentials
  baseurl_source: spec
  description: The Referentials API from Alkemics — 1 operation(s) for referentials.
  name: Alkemics Referentials API
  slug: alkemics-referentials-api
- baseURL: https://apis.supplierxm.salsify.com/rfp/public/
  baseurl_source: spec
  description: The Rfps API from Alkemics — 2 operation(s) for rfps.
  name: Alkemics Rfps API
  slug: alkemics-rfps-api
- baseURL: https://apis.supplierxm.salsify.com/public/v1/supplier
  baseurl_source: spec
  description: The Supplier API from Alkemics — 1 operation(s) for supplier.
  name: Alkemics Supplier API
  slug: alkemics-supplier-api
- baseURL: https://apis.supplierxm.salsify.com/public/v1/tariffs
  baseurl_source: spec
  description: The Tariff API from Alkemics — 1 operation(s) for tariff.
  name: Alkemics Tariff API
  slug: alkemics-tariff-api
- baseURL: https://apis.supplierxm.salsify.com/auth
  baseurl_source: spec
  description: The Token API from Alkemics — 1 operation(s) for token.
  name: Alkemics Token API
  slug: alkemics-token-api
- baseURL: https://apis.supplierxm.salsify.com/public/v1/products/requests
  baseurl_source: spec
  description: The Track API from Alkemics — 2 operation(s) for track.
  name: Alkemics Track API
  slug: alkemics-track-api
- baseURL: https://apis.supplierxm.salsify.com/rfp/public/
  baseurl_source: spec
  description: The Webhook API from Alkemics — 1 operation(s) for webhook.
  name: Alkemics Webhook API
  slug: alkemics-webhook-api
- baseURL: https://apis.supplierxm.salsify.com/rfp/public/
  baseurl_source: spec
  description: The Webhooks API from Alkemics — 1 operation(s) for webhooks.
  name: Alkemics Webhooks API
  slug: alkemics-webhooks-api
- baseURL: https://apis.supplierxm.salsify.com/rfp/public/
  baseurl_source: spec
  description: The Webhooks Events API from Alkemics — 1 operation(s) for webhooks events.
  name: Alkemics Webhooks Events API
  slug: alkemics-webhooks-events-api
artifact_total: 58
asyncapis:
- description: ''
  name: Salsify Webhooks
  slug: salsify-webhooks
collections:
- collection_type: open
  name: Salsify Digital Assets API
  slug: open-salsify-digital-assets-api
- collection_type: open
  name: Non-v1 endpoints Export Runs API
  slug: open-salsify-export-runs-api
- collection_type: open
  name: Non-v1 endpoints Imports API
  slug: open-salsify-imports-api
- collection_type: open
  name: No API Explorer (for destructive calls & not well defined parameters) Lists API
  slug: open-salsify-lists-api
- collection_type: open
  name: Settings <org ID> <org ID> API
  slug: open-salsify-org-id-api
- collection_type: open
  name: Salsify Products API
  slug: open-salsify-products-api
- collection_type: open
  name: Salsify Properties API
  slug: open-salsify-properties-api
- collection_type: open
  name: No API Explorer (for destructive calls & not well defined parameters) Record Types API
  slug: open-salsify-record-types-api
- collection_type: open
  name: Salsify Records API
  slug: open-salsify-records-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.salsify.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/salsify/capabilities/salsify-capability-edges.yml
  title: Salsify Business Capability Map
  type: CapabilityMap
  url: capabilities/salsify-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/salsify/security/salsify-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/salsify-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.salsify.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.salsify.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.salsify.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developers.salsify.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.salsify.com/docs/integration-with-salsify
- group: auth
  href: https://artifacts.apis.io/salsify/authentication/salsify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salsify-authentication.yml
- group: auth
  href: https://artifacts.apis.io/salsify/scopes/salsify-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/salsify-scopes.yml
- group: operate
  title: ''
  type: Support
  url: https://help.salsify.com/ProductXM/s/
- group: company
  title: ''
  type: Blog
  url: https://www.salsify.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/salsify
- group: start
  title: ''
  type: SignUp
  url: https://www.salsify.com/demo
- group: start
  title: ''
  type: Login
  url: https://app.salsify.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salsify.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salsify.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.salsify.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.salsify.com/security-and-reliability
- group: auth
  href: https://artifacts.apis.io/salsify/security/salsify-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/salsify-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/salsify/changelog/salsify-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/salsify-changelog.yml
- group: build
  href: https://artifacts.apis.io/salsify/packages/salsify-packages.yml
  title: ''
  type: Packages
  url: packages/salsify-packages.yml
- group: build
  href: https://artifacts.apis.io/salsify/packages/salsify-packages.yml
  title: ''
  type: SDKs
  url: packages/salsify-packages.yml
- group: agent
  href: https://artifacts.apis.io/salsify/well-known/salsify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salsify-well-known.yml
- group: design
  href: https://artifacts.apis.io/salsify/conformance/salsify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salsify-conformance.yml
- group: design
  href: https://artifacts.apis.io/salsify/errors/salsify-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/salsify-problem-types.yml
- group: design
  href: https://artifacts.apis.io/salsify/lifecycle/salsify-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/salsify-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/salsify/conventions/salsify-conventions.yml
  title: ''
  type: Conventions
  url: conventions/salsify-conventions.yml
- group: design
  href: https://artifacts.apis.io/salsify/data-model/salsify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/salsify-data-model.yml
- group: operate
  href: https://artifacts.apis.io/salsify/rate-limits/salsify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/salsify-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/salsify/asyncapi/salsify-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/salsify-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/salsify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/salsify/agentic-access/salsify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salsify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/salsify/security/salsify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salsify-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://www.salsify.com/responsible-disclosure
- group: other
  href: https://artifacts.apis.io/salsify/overlays/salsify-api-settings-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/salsify-api-settings-overlay.yaml
- group: other
  href: https://artifacts.apis.io/salsify/overlays/salsify-write-operations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/salsify-write-operations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/salsify/overlays/salsify-non-v1-endpoints-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/salsify-non-v1-endpoints-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/salsify/llms/salsify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salsify-llms.txt
- group: commercial
  href: https://artifacts.apis.io/salsify/terms/salsify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/salsify-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/salsify/privacy/salsify-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/salsify-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/salsify/compliance/salsify-compliance.yml
  title: ''
  type: Attestations
  url: compliance/salsify-compliance.yml
- group: other
  href: https://artifacts.apis.io/salsify/eligibility/salsify-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/salsify-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/salsify/ai-preferences/salsify-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/salsify-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/salsify/data-license/salsify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/salsify-data-license.yml
- group: build
  title: github.com/alkemics — organization survived the acquisition, now labelled "Salsify SupplierXM"
  type: GitHubOrganization
  url: https://github.com/alkemics
- group: docs
  title: SupplierXM by Salsify API Reference (successor to the Alkemics API)
  type: Documentation
  url: https://docs.supplierxm.salsify.com/reference
created: '2026-08-02'
description: Salsify is a product experience management (PXM) and supplier experience management (SXM) platform used by brands, distributors and retailers to centralize product content, digital assets and syndication to the digital shelf. The Salsify platform exposes a REST API at app.salsify.com/api/v1/orgs covering products, records, properties, digital assets, list membership, imports and export runs, an early-access GraphQL API at api.salsify.com/graphql for accounts, organizations and configuration manifests, a webhook surface for product, digital asset, channel and import events with X.509/SHA-256 signature verification, and an OAuth 2.0 authorization server plus a first-party Model Context Protocol server at app.salsify.com/mcp.
graphqls:
- description: 'updatedAt: 2026-05-19T13:41:04.000Z'
  name: GraphQL Schema Overview
  slug: salsify-graphql-schema-overview
image: https://www.salsify.com/hubfs/Salsify%20-%20Product%20Experience%20Management%20PXM%20-%20Feature%20Image.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.salsify.com over HTTP.
  name: Salsify MCP Server
  slug: salsify
modified: '2026-10-06'
name: Salsify
nav: Providers
network: true
overview: 'Salsify publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Digital Assets API, Export Runs API, Imports API, and 30 more. Tagged areas include Company, Product Experience Management, Product Information Management, Digital Asset Management, and Commerce.


  The Salsify catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Salsify''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, signup flow, and 40 more developer resources.'
random_paper: 3
rate_limits:
- limit_count: 2
  name: Salsify Rate Limits
  slug: salsify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Salsify API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 5
  slug: salsify-rules
scopes:
- name: Salsify Scopes
  scope_count: 2
  slug: salsify-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.12
  coverage:
    artifact_dirs: 41
    catalog_earned: 42.5
    catalog_earned_first_party: 8.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 64.2
    developer_ergonomics: 64.5
    discoverability: 63.3
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 66.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 71.0
      total: 31
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/salsify/salsify-2026-08-17T081714.png
security:
- kind: authentication
  name: Salsify Authentication
  slug: salsify-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Salsify Domain Security
  slug: salsify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Salsify Vulnerability Disclosure
  slug: salsify-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Salsify Trust Center
  slug: salsify-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2013
skill_count: 5
skills:
- name: Bulk upsert Salsify products
  slug: salsify-bulk-upsert-products
  url: https://artifacts.apis.io/salsify/skills/salsify-bulk-upsert-products.md
- name: Export a Salsify catalog and collect the result
  slug: salsify-export-catalog
  url: https://artifacts.apis.io/salsify/skills/salsify-export-catalog.md
- name: Manage Salsify digital assets
  slug: salsify-manage-digital-assets
  url: https://artifacts.apis.io/salsify/skills/salsify-manage-digital-assets.md
- name: Model Salsify records and properties
  slug: salsify-model-records-and-properties
  url: https://artifacts.apis.io/salsify/skills/salsify-model-records-and-properties.md
- name: Run a Salsify JSON import end to end
  slug: salsify-run-json-import
  url: https://artifacts.apis.io/salsify/skills/salsify-run-json-import.md
slug: salsify
tags:
- Company
- Product Experience Management
- Product Information Management
- Digital Asset Management
- Commerce
- Retail
- Syndication
- Data Management
- Software-as-a-Service
- Applicative Saas
- Product Content
- Consumer Packaged Goods
- E-Commerce
- Data Syndication
website: https://www.salsify.com/
---
