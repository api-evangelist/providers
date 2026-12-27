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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Ariba Guided Buying Agentic Access
  operation_count: 6
  slug: ariba-guided-buying-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 2
apis:
- baseURL: https://openapi.ariba.com/api/asset-management/v1/prod
  baseurl_source: contract
  description: Asset requisition retrieval and update operations
  name: Ariba Guided Buying Requisitions API
  slug: ariba-guided-buying-requisitions-api
- baseURL: https://openapi.ariba.com/api/catalog-shop/v1/prod
  baseurl_source: declared
  description: Catalog shop search and retrieval operations
  name: Ariba Guided Buying Shops API
  slug: ariba-guided-buying-shops-api
arazzos:
- description: Find an in-progress asset requisition and assign a unique asset number to its line item.
  name: Ariba Guided Buying Assign Asset Numbers
  slug: ariba-guided-buying-assign-asset-numbers-workflow
- description: Open a shop, get a typeahead suggestion, then list the matching catalog items.
  name: Ariba Guided Buying Browse Shop Catalog
  slug: ariba-guided-buying-browse-shop-catalog-workflow
- description: Find a catalog item, locate an in-progress asset requisition, and assign an asset number.
  name: Ariba Guided Buying Catalog To Asset Assignment
  slug: ariba-guided-buying-catalog-to-asset-assignment-workflow
- description: Assign an asset number to an in-progress requisition, then re-count the remaining backlog.
  name: Ariba Guided Buying Complete And Verify Requisitions
  slug: ariba-guided-buying-complete-and-verify-requisitions-workflow
- description: Count then page through the in-progress asset requisitions in the Asset Workbench.
  name: Ariba Guided Buying Inventory Asset Requisitions
  slug: ariba-guided-buying-inventory-asset-requisitions-workflow
- description: Search a shop with items and facets expanded, then refine the item list by a search term.
  name: Ariba Guided Buying Search Shop With Facets
  slug: ariba-guided-buying-search-shop-with-facets-workflow
- description: Turn a partial search term into a suggestion, then list matching catalog items.
  name: Ariba Guided Buying Typeahead Catalog Search
  slug: ariba-guided-buying-typeahead-catalog-search-workflow
artifact_total: 80
collections:
- collection_type: postman
  name: Ariba Guided Buying - Asset Management API
  slug: postman-ariba-guided-buying-asset-management-api
- collection_type: postman
  name: Ariba Guided Buying - Public Catalogs Shop API
  slug: postman-ariba-guided-buying-catalog-shop-api
- collection_type: open
  name: Ariba Guided Buying - Asset Management Requisitions API
  slug: open-ariba-guided-buying-requisitions-api
- collection_type: open
  name: Ariba Guided Buying - Asset Management Requisitions Shops API
  slug: open-ariba-guided-buying-shops-api
common:
- group: design
  href: https://artifacts.apis.io/ariba-guided-buying/rules/ariba-guided-buying-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ariba-guided-buying-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ariba-guided-buying/rules/ariba-guided-buying-rules.yml
  title: ''
  type: Spectral
  url: rules/ariba-guided-buying-rules.yml
- group: design
  href: https://artifacts.apis.io/ariba-guided-buying/rules/ariba-guided-buying-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ariba-guided-buying-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ariba-guided-buying/json-ld/ariba-guided-buying-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ariba-guided-buying-context.jsonld
- group: design
  href: https://artifacts.apis.io/ariba-guided-buying/vocabulary/ariba-guided-buying-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ariba-guided-buying-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ariba-guided-buying/data-model/ariba-guided-buying-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ariba-guided-buying-data-model.yml
- group: design
  href: https://artifacts.apis.io/ariba-guided-buying/conventions/ariba-guided-buying-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ariba-guided-buying-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ariba-guided-buying/security/ariba-guided-buying-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ariba-guided-buying-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ariba-guided-buying/errors/ariba-guided-buying-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ariba-guided-buying-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ariba-guided-buying/conformance/ariba-guided-buying-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ariba-guided-buying-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ariba-guided-buying/well-known/ariba-guided-buying-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ariba-guided-buying-security.txt
- group: auth
  href: https://artifacts.apis.io/ariba-guided-buying/well-known/ariba-guided-buying-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ariba-guided-buying-help-security.txt
- group: agent
  href: https://artifacts.apis.io/ariba-guided-buying/well-known/ariba-guided-buying-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ariba-guided-buying-well-known.yml
- group: other
  href: https://artifacts.apis.io/ariba-guided-buying/hosts/ariba-guided-buying-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ariba-guided-buying-hosts.yml
- group: other
  href: https://artifacts.apis.io/ariba-guided-buying/vendors/ariba-guided-buying-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ariba-guided-buying-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/ariba-guided-buying/plans/ariba-guided-buying-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ariba-guided-buying-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ariba-guided-buying/rate-limits/ariba-guided-buying-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ariba-guided-buying-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ariba-guided-buying/finops/ariba-guided-buying-finops.yml
  title: ''
  type: FinOps
  url: finops/ariba-guided-buying-finops.yml
- group: other
  title: Sap
  type: ParentCompany
  url: https://apis.io/providers/sap/
- group: agent
  href: https://artifacts.apis.io/ariba-guided-buying/agentic-access/ariba-guided-buying-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ariba-guided-buying-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ariba-guided-buying/security/ariba-guided-buying-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ariba-guided-buying-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ariba-guided-buying/security/ariba-guided-buying-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ariba-guided-buying-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ariba-guided-buying/authentication/ariba-guided-buying-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ariba-guided-buying-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ariba-guided-buying/overview
- group: design
  href: https://artifacts.apis.io/ariba-guided-buying/arazzo/ariba-guided-buying-assign-asset-numbers-workflow.yml
  title: Ariba Guided Buying Assign Asset Numbers
  type: Arazzo
  url: arazzo/ariba-guided-buying-assign-asset-numbers-workflow.yml
- group: design
  href: https://artifacts.apis.io/ariba-guided-buying/arazzo/ariba-guided-buying-browse-shop-catalog-workflow.yml
  title: Ariba Guided Buying Browse Shop Catalog
  type: Arazzo
  url: arazzo/ariba-guided-buying-browse-shop-catalog-workflow.yml
- group: design
  href: https://artifacts.apis.io/ariba-guided-buying/arazzo/ariba-guided-buying-catalog-to-asset-assignment-workflow.yml
  title: Ariba Guided Buying Catalog To Asset Assignment
  type: Arazzo
  url: arazzo/ariba-guided-buying-catalog-to-asset-assignment-workflow.yml
- group: design
  href: https://artifacts.apis.io/ariba-guided-buying/arazzo/ariba-guided-buying-complete-and-verify-requisitions-workflow.yml
  title: Ariba Guided Buying Complete And Verify Requisitions
  type: Arazzo
  url: arazzo/ariba-guided-buying-complete-and-verify-requisitions-workflow.yml
- group: design
  href: https://artifacts.apis.io/ariba-guided-buying/arazzo/ariba-guided-buying-inventory-asset-requisitions-workflow.yml
  title: Ariba Guided Buying Inventory Asset Requisitions
  type: Arazzo
  url: arazzo/ariba-guided-buying-inventory-asset-requisitions-workflow.yml
- group: design
  href: https://artifacts.apis.io/ariba-guided-buying/arazzo/ariba-guided-buying-search-shop-with-facets-workflow.yml
  title: Ariba Guided Buying Search Shop With Facets
  type: Arazzo
  url: arazzo/ariba-guided-buying-search-shop-with-facets-workflow.yml
- group: design
  href: https://artifacts.apis.io/ariba-guided-buying/arazzo/ariba-guided-buying-typeahead-catalog-search-workflow.yml
  title: Ariba Guided Buying Typeahead Catalog Search
  type: Arazzo
  url: arazzo/ariba-guided-buying-typeahead-catalog-search-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://www.sap.com/products/spend-management/guided-buying.html
- group: docs
  title: ''
  type: Documentation
  url: https://help.sap.com/docs/ariba-apis
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sap.com/docs/ariba-apis/help-for-sap-ariba-developer-portal/sap-ariba-developer-portal-quick-start-guide-for-developers
- group: start
  title: ''
  type: Portal
  url: https://developer.ariba.com
- group: auth
  title: ''
  type: Authentication
  url: https://help.sap.com/docs/ariba-apis/help-for-sap-ariba-developer-portal/sap-ariba-developer-portal-authentication
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sap.com/corporate/en/legal/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sap.com/about/legal/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://help.sap.com/ariba
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SAP-samples
- group: build
  title: SAP Ariba Extensibility Samples
  type: CodeExamples
  url: https://github.com/SAP-samples/ariba-extensibility-samples
- group: design
  href: https://artifacts.apis.io/ariba-guided-buying/rules/ariba-guided-buying-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/ariba-guided-buying-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ariba-guided-buying/vocabulary/ariba-guided-buying-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/ariba-guided-buying-vocabulary.yaml
- group: other
  href: https://artifacts.apis.io/ariba-guided-buying/privacy/ariba-guided-buying-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ariba-guided-buying-privacy-policy.yml
coverage:
  checked: '2026-11-25'
  detail: The Guided Buying APIs on openapi.ariba.com refuse anonymous requests (403) and the specs on developer.ariba.com / api.sap.com sit behind an SAP login, so the catalog contracts remain documentation-generated.
  evidence:
  - status: 403
    url: https://openapi.ariba.com/openapi.json
  - status: 200
    url: https://developer.ariba.com/llms.txt
  reason: auth-required
  state: gated
created: '2024-01-01'
description: SAP Ariba Guided Buying provides a consumer-like shopping experience for enterprise procurement, enabling employees to find and purchase goods and services through an intuitive catalog-driven interface with built-in approval workflows and policy compliance.
examples:
- key_count: 5
  name: Asset Management Api Asset Line Item Example
  slug: asset-management-api-asset-line-item-example
- key_count: 3
  name: Asset Management Api Asset Line Item Update Example
  slug: asset-management-api-asset-line-item-update-example
- key_count: 1
  name: Asset Management Api Batch Asset Update Request Example
  slug: asset-management-api-batch-asset-update-request-example
- key_count: 3
  name: Asset Management Api Batch Update Response Example
  slug: asset-management-api-batch-update-response-example
- key_count: 1
  name: Asset Management Api Count Response Example
  slug: asset-management-api-count-response-example
- key_count: 6
  name: Asset Management Api Requisition Example
  slug: asset-management-api-requisition-example
- key_count: 2
  name: Asset Management Api Requisitions Response Example
  slug: asset-management-api-requisitions-response-example
- key_count: 1
  name: Catalog Shop Api Auto Complete Response Example
  slug: catalog-shop-api-auto-complete-response-example
- key_count: 8
  name: Catalog Shop Api Catalog Item Example
  slug: catalog-shop-api-catalog-item-example
- key_count: 2
  name: Catalog Shop Api Facet Example
  slug: catalog-shop-api-facet-example
- key_count: 2
  name: Catalog Shop Api Facet Value Example
  slug: catalog-shop-api-facet-value-example
- key_count: 1
  name: Catalog Shop Api Items Response Example
  slug: catalog-shop-api-items-response-example
- key_count: 3
  name: Catalog Shop Api Shop Response Example
  slug: catalog-shop-api-shop-response-example
features:
- description: Provides employees with an intuitive catalog-driven shopping interface similar to consumer e-commerce applications.
  name: Consumer-Like Shopping Experience
- description: Full-text search with typeahead autocomplete for finding catalog items from suppliers on SAP Business Network.
  name: Catalog Search and Typeahead
- description: Built-in procurement policy checks ensure purchases comply with organizational spending rules and approval workflows.
  name: Policy Compliance Enforcement
- description: Integrates with SAP ERP asset management to assign and track asset numbers on requisition line items.
  name: Asset Management Integration
- description: Secure API access using OAuth 2.0 client credentials flow with per-API credentials.
  name: OAuth 2.0 Authentication
- description: Retrieves filter facets alongside catalog items enabling refined product browsing and discovery.
  name: Faceted Search
finops:
- has_sources: false
  method: generated
  name: Ariba Guided Buying Finops
  primary_unit: request
  service_category: API
  slug: ariba-guided-buying-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ariba-guided-buying.png
integrations:
- description: Integrates with SAP S/4HANA Cloud Public Edition for purchase request creation and order management.
  name: SAP S/4HANA Cloud
- description: Connects to SAP Business Network to access public supplier catalogs and pricing.
  name: SAP Business Network
- description: Integrates with SAP ERP systems for asset management and purchase order creation.
  name: SAP ERP
- description: Extends SAP Ariba functionality through SAP Integration Suite for custom workflows and data transformations.
  name: SAP Integration Suite
json_schemas:
- name: AssetLineItem
  property_count: 5
  slug: asset-management-api-asset-line-item
- name: AssetLineItemUpdate
  property_count: 3
  slug: asset-management-api-asset-line-item-update
- name: BatchAssetUpdateRequest
  property_count: 1
  slug: asset-management-api-batch-asset-update-request
- name: BatchUpdateResponse
  property_count: 3
  slug: asset-management-api-batch-update-response
- name: CountResponse
  property_count: 1
  slug: asset-management-api-count-response
- name: Requisition
  property_count: 6
  slug: asset-management-api-requisition
- name: RequisitionsResponse
  property_count: 2
  slug: asset-management-api-requisitions-response
- name: AutoCompleteResponse
  property_count: 1
  slug: catalog-shop-api-auto-complete-response
- name: CatalogItem
  property_count: 8
  slug: catalog-shop-api-catalog-item
- name: Facet
  property_count: 2
  slug: catalog-shop-api-facet
- name: FacetValue
  property_count: 2
  slug: catalog-shop-api-facet-value
- name: ItemsResponse
  property_count: 1
  slug: catalog-shop-api-items-response
- name: ShopResponse
  property_count: 3
  slug: catalog-shop-api-shop-response
json_structures:
- name: Asset Management Api Asset Line Item Structure
  property_count: 5
  slug: asset-management-api-asset-line-item-structure
- name: Asset Management Api Asset Line Item Update Structure
  property_count: 3
  slug: asset-management-api-asset-line-item-update-structure
- name: Asset Management Api Batch Asset Update Request Structure
  property_count: 1
  slug: asset-management-api-batch-asset-update-request-structure
- name: Asset Management Api Batch Update Response Structure
  property_count: 3
  slug: asset-management-api-batch-update-response-structure
- name: Asset Management Api Count Response Structure
  property_count: 1
  slug: asset-management-api-count-response-structure
- name: Asset Management Api Requisition Structure
  property_count: 6
  slug: asset-management-api-requisition-structure
- name: Asset Management Api Requisitions Response Structure
  property_count: 2
  slug: asset-management-api-requisitions-response-structure
- name: Catalog Shop Api Auto Complete Response Structure
  property_count: 1
  slug: catalog-shop-api-auto-complete-response-structure
- name: Catalog Shop Api Catalog Item Structure
  property_count: 8
  slug: catalog-shop-api-catalog-item-structure
- name: Catalog Shop Api Facet Structure
  property_count: 2
  slug: catalog-shop-api-facet-structure
- name: Catalog Shop Api Facet Value Structure
  property_count: 2
  slug: catalog-shop-api-facet-value-structure
- name: Catalog Shop Api Items Response Structure
  property_count: 1
  slug: catalog-shop-api-items-response-structure
- name: Catalog Shop Api Shop Response Structure
  property_count: 3
  slug: catalog-shop-api-shop-response-structure
jsonld:
- class_count: 8
  name: Ariba Guided Buying Asset Management Api Context
  property_count: 17
  slug: ariba-guided-buying-asset-management-api-context
- class_count: 7
  name: Ariba Guided Buying Catalog Shop Api Context
  property_count: 15
  slug: ariba-guided-buying-catalog-shop-api-context
- class_count: 14
  name: Ariba Guided Buying Context
  property_count: 35
  slug: ariba-guided-buying-context
layout: provider
modified: '2026-08-21'
name: Ariba Guided Buying
nav: Providers
network: true
overview: 'Ariba Guided Buying is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Requisitions API and Shops API. Tagged areas include B2B, Catalog, ERP, Procurement, and Requisitions.


  The Ariba Guided Buying catalog on APIs.io includes 3 JSON-LD contexts and 3 Spectral governance rulesets.


  Ariba Guided Buying''s developer surface includes authentication, documentation, getting-started guide, developer portal, support, code examples, and 38 more developer resources.'
plans:
- name: Ariba Guided Buying Plans Pricing
  plan_count: 3
  slug: ariba-guided-buying-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Ariba Guided Buying Rate Limits
  slug: ariba-guided-buying-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ariba Guided Buying — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ariba-guided-buying-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Ariba Guided Buying API Rules
  rule_count: 68
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 1
  slug: ariba-guided-buying-rules
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Ariba Guided Buying API Rules
  rule_count: 39
  severity_counts:
    error: 16
    hint: 0
    info: 4
    warn: 19
  slug: ariba-guided-buying-spectral-rules
scopes:
- name: Ariba Guided Buying Scopes
  scope_count: 0
  slug: ariba-guided-buying-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.4
  coverage:
    artifact_dirs: 34
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 35.4
    developer_ergonomics: 19.8
    discoverability: 83.9
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ariba-guided-buying/ariba-guided-buying-2026-07-25T201151.png
security:
- kind: authentication
  name: Ariba Guided Buying Authentication
  slug: ariba-guided-buying-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Ariba Guided Buying Domain Security
  slug: ariba-guided-buying-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ariba Guided Buying Vulnerability Disclosure
  slug: ariba-guided-buying-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ariba-guided-buying
tags:
- B2B
- Catalog
- ERP
- Procurement
- Requisitions
- SAP
- Supply Chain
use_cases:
- description: Enable employees to browse and purchase approved goods from supplier catalogs without manual procurement processes.
  name: Employee Self-Service Procurement
- description: Import asset records from SAP ERP and assign unique asset values to line items on approved requisitions.
  name: ERP Asset Record Import
- description: Integrate SAP Ariba Buying with SAP S/4HANA Cloud Public Edition to access public supplier catalogs on SAP Business Network.
  name: Catalog Integration
- description: Automate retrieval and processing of asset-based requisitions through the Asset Workbench workflow.
  name: Requisition Automation
website: https://www.sap.com/products/spend-management/guided-buying.html
---
