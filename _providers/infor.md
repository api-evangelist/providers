---
access_model:
  confidence: high
  label: Contact sales · API access bundled with a CloudSuite subscription
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - probe
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Infor Agentic Access
  operation_count: 66
  slug: infor-agentic-access
  summary_line: 66 operations · 15 acting
api_count: 1
apis:
- description: The Infor M3 (CloudSuite Industrial) APIs provide access to production orders, inventory management, supply chain planning, and financial data for discrete and process manufacturing enterprises. The M
  name: Infor M3 / LN CloudSuite Industrial API
  slug: infor-m3-api
- description: 'Infor XtendM3 provides a Java SDK for extending and customizing Infor M3 (CloudSuite Industrial) business logic without modifying core code. Extensions are deployed and executed within the M3 runtime '
  name: Infor XtendM3 API
  slug: infor-xtendm3-api
- description: Infor CloudSuite Financials APIs provide integration with general ledger, accounts payable, accounts receivable, cash management, and financial reporting for enterprise finance operations.
  name: Infor CloudSuite Financials API
  slug: infor-cloudsuite-financials-api
- description: The Infor Document Management REST API, published on the Infor Developer Portal at developer.infor.com/api and served through the ION API Gateway under the IDM suite path. It covers the content reposi
  name: Infor Document Management (IDM) API
  slug: infor-idm-api
- baseURL: https://mingle-ionapi.inforcloudsuite.com/{tenant}/M3
  baseurl_source: declared
  description: The Contents API from Infor — 7 operation(s) for contents.
  name: Infor Contents API
  phrasing_intents:
  - id: getContents
    intent: List documentation content items
    question: What documentation content items are available?
  - id: getContentsSearchFindByContentIdByContentId
    intent: Get a content item by its content id
    question: How do I fetch a single content item when I know its content id?
  - id: getContentScreens
    intent: List content screens
    question: Which content screens are available for a product?
  - id: getContentsLatestDocVersion
    intent: Get the latest version of a document
    question: What is the latest version of a product document in a given language?
  - id: getContentsLatestDocVersionDetail
    intent: Get detail of the latest document version
    question: Can I get detailed information about the latest version of a document?
  - id: getContentsContentAudience
    intent: Get the audience of a content item
    question: Who is the target audience of a specific content item?
  - id: getContentsSupportedLanguages
    intent: List languages with content for a document version
    question: Which languages have active content for a document version?
  phrasing_ops: 7
  slug: infor-contents-api
- baseURL: https://mingle-ionapi.inforcloudsuite.com/{tenant}/M3
  baseurl_source: declared
  description: The ICUA API from Infor — 5 operation(s) for icua.
  name: Infor ICUA API
  phrasing_intents:
  - id: getIcuaLanguageMappings
    intent: List ICUA language mappings
    question: Which ICUA languages are supported in the documentation?
  - id: getIcuaLanguageMappingsSearchFindByIcuaLanguageByIcuaLanguage
    intent: Find ICUA language mappings for a language
    question: What ICUA language mappings exist for a given language?
  - id: getIcuaProductVersionMappings
    intent: List ICUA product version mappings
    question: Which product version mappings exist for ICUA?
  - id: getIcuaProductVersionMappingsSearchFindByIcuaProductByIcuaProduct
    intent: Find ICUA product version mappings for a product
    question: What product version mappings exist for a given product?
  - id: getIcuaContent
    intent: Get ICUA documentation content
    question: Where can I read the documentation for a screen in a product version and language?
  phrasing_ops: 5
  slug: infor-icua-api
- baseURL: https://mingle-ionapi.inforcloudsuite.com/{tenant}/M3
  baseurl_source: declared
  description: The Languages API from Infor — 1 operation(s) for languages.
  name: Infor Languages API
  phrasing_intents:
  - id: getLanguages
    intent: List supported languages
    question: Which languages does the API support?
  phrasing_ops: 1
  slug: infor-languages-api
- baseURL: https://mingle-ionapi.inforcloudsuite.com/{tenant}/M3
  baseurl_source: declared
  description: The Products API from Infor — 18 operation(s) for products.
  name: Infor Products API
  phrasing_intents:
  - id: getProducts
    intent: List all products
    question: Which products are available in the product catalog?
  - id: getRedirectUrl
    intent: Get a redirect URL for a document
    question: How do I get a link to a specific product document?
  - id: getRedirectUrlmapping
    intent: List redirect URL mappings
    question: What redirect URL mappings exist?
  - id: getProductDeploymentTypes
    intent: List product deployment types
    question: What deployment types are available for products?
  - id: getProductLanguages
    intent: List product languages
    question: Which languages are supported for product documentation?
  - id: getProductLanguagesSearchFindByLanguageByLanguage
    intent: Find product languages for a language
    question: Which product languages match a given language ID?
  - id: getProductSolutions
    intent: List product solutions
    question: What product solutions are available?
  - id: getProductSolutionsSearchFindBySolutionIdBySolutionId
    intent: Find a product solution by ID
    question: Can I look up one product solution by its solution ID?
  phrasing_ops: 18
  slug: infor-products-api
- baseURL: https://mingle-ionapi.inforcloudsuite.com/{tenant}/M3
  baseurl_source: declared
  description: The RecentTopics API from Infor — 2 operation(s) for recenttopics.
  name: Infor Recent Topics API
  phrasing_intents:
  - id: postRecentTopicsRecord
    intent: Record a recent topic visit
    question: How do I record a user's visit to a documentation topic?
  - id: getRecentTopicsGetAll
    intent: List my recently visited documentation topics
    question: Which documentation topics has the logged-in user visited recently?
  phrasing_ops: 2
  slug: infor-recenttopics-api
- baseURL: https://mingle-ionapi.inforcloudsuite.com/{tenant}/M3
  baseurl_source: declared
  description: The S3 Docs API from Infor — 1 operation(s) for s3 docs.
  name: Infor S3 Docs API
  phrasing_intents:
  - id: getContentsSearchGetDocsHeadings
    intent: Get documentation headings for a doc
    question: What high-level tabs are in a product's documentation?
  phrasing_ops: 1
  slug: infor-s3-docs-api
- baseURL: https://mingle-ionapi.inforcloudsuite.com/{tenant}/M3
  baseurl_source: declared
  description: The Search API from Infor — 6 operation(s) for search.
  name: Infor Search API
  phrasing_intents:
  - id: postSearchSave
    intent: Save a search for later
    question: How do I save a search so I can run it again later?
  - id: getSearch
    intent: List my saved searches
    question: Which saved searches do I have in Infor Docs?
  - id: deleteSearchDeleteByIdById
    intent: Delete a saved search
    question: How do I delete a saved search?
  - id: postSearchDocs
    intent: Search documentation
    question: How do I search the product documentation?
  - id: putSearchUpdateOrder
    intent: Reorder saved searches
    question: How can I change the order my saved searches appear in?
  - id: getGetCacheStatus
    intent: Check the search cache status
    question: Is the search cache up to date?
  phrasing_ops: 6
  slug: infor-search-api
- baseURL: https://mingle-ionapi.inforcloudsuite.com/{tenant}/M3
  baseurl_source: declared
  description: The Security API from Infor — 4 operation(s) for security.
  name: Infor Security API
  phrasing_intents:
  - id: postGetToken
    intent: Get a bearer token for the API
    question: How do I get a bearer token to call the Infor Security API?
  - id: postGetConciergeToken
    intent: Get a concierge token
    question: How do I get a concierge token for the service?
  - id: postGetSearchToken
    intent: Get a token for the Search API
    question: How do I get a token to call the Search API?
  - id: postGetConciergeV2Token
    intent: Get a GenAI bearer token for v2 calls
    question: How do I get a GenAI bearer token for service-to-service v2 calls?
  phrasing_ops: 4
  slug: infor-security-api
- baseURL: https://mingle-ionapi.inforcloudsuite.com/{tenant}/M3
  baseurl_source: declared
  description: The Solutions API from Infor — 3 operation(s) for solutions.
  name: Infor Solutions API
  phrasing_intents:
  - id: getSolutions
    intent: List all solutions
    question: What solutions are available?
  - id: getSolutionsSearchFindByActiveTrueOrderByPositionAsc
    intent: List active solutions in position order
    question: Which solutions are active and sorted by position?
  - id: getSolutionLanguages
    intent: List solution languages
    question: What languages are supported for solutions?
  phrasing_ops: 3
  slug: infor-solutions-api
- baseURL: https://mingle-ionapi.inforcloudsuite.com/{tenant}/M3
  baseurl_source: declared
  description: The UserFavorites API from Infor — 7 operation(s) for userfavorites.
  name: Infor User Favorites API
  phrasing_intents:
  - id: postUserFavoritesSaveFav
    intent: Save a favorite
    question: How do I save a favorite document for my user?
  - id: putUserFavoritesUpdateOrder
    intent: Reorder a favorite
    question: How do I move a favorite to a new position?
  - id: getUserFavoritesGetAllFavs
    intent: List all my favorites
    question: What favorites have I saved?
  - id: getUserFavoritesGetFavsByProductCodeByVersionByLanguage
    intent: List favorites for a product version and language
    question: Which favorites exist for a product in a given language?
  - id: patchUserFavoritesRenameFavByIdByPubtitle
    intent: Rename a favorite
    question: How do I rename a saved favorite?
  - id: deleteUserFavoritesDeleteFavById
    intent: Delete a favorite
    question: How do I remove one favorite?
  - id: deleteUserFavoritesDeleteAllFavs
    intent: Delete all my favorites
    question: How do I clear every favorite I've saved?
  phrasing_ops: 7
  slug: infor-userfavorites-api
- baseURL: https://mingle-ionapi.inforcloudsuite.com/{tenant}/M3
  baseurl_source: declared
  description: The Web API from Infor — 12 operation(s) for web.
  name: Infor Web API
  phrasing_intents:
  - id: getWebOptions
    intent: Get web feature settings
    question: What web features are enabled for the documentation site?
  - id: getWebActiveProducts
    intent: List active web products
    question: Which product codes are active on the web?
  - id: postWebFilterSearchData
    intent: Search documentation filters
    question: How do I get the filter search data for documentation?
  - id: getWebActiveProductsAndSolutions
    intent: List active products and solutions
    question: What active products and solutions are available?
  - id: getWebArchiveProducts
    intent: List archived web products
    question: What is the active product code for a product long name?
  - id: getWebArchiveProductsAndSolutions
    intent: List archived products and solutions
    question: What archived products and solutions exist?
  - id: getWebProductCodeFromProductShortnameByProductShortname
    intent: Get product code from short name
    question: What product code matches a given short name?
  - id: getWebProductCodesByProductShortnames
    intent: Map short names to product codes
    question: Can I get product codes for several short names at once?
  phrasing_ops: 12
  slug: infor-web-api
artifact_total: 33
asyncapis:
- description: Infor ION event framework AsyncAPI specification for event-driven integrations with Infor CloudSuite applications. The ION Event Hub publishes business events when transactions occur in Infor applicat
  name: Infor ION Events
  slug: infor-ion-events-asyncapi
collections:
- collection_type: open
  name: Infor ION API Gateway
  slug: open-infor-ion-api-gateway
- collection_type: open
  name: Infor ION API Gateway ION Documents API
  slug: open-infor-ion-documents-api
- collection_type: open
  name: Infor ION API Gateway ION Documents M3 API API
  slug: open-infor-m3-api-api
common:
- group: other
  href: https://artifacts.apis.io/infor/capabilities/infor-capability-edges.yml
  title: Infor Business Capability Map
  type: CapabilityMap
  url: capabilities/infor-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/infor/overlays/infor-ion-documents-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infor-ion-documents-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infor/overlays/infor-m3-api-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infor-m3-api-api-overlay.yaml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.infor.com/products
- group: agent
  href: https://artifacts.apis.io/infor/agentic-access/infor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/infor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/infor/security/infor-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/infor-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/infor/security/infor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/infor/authentication/infor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infor-authentication.yml
- group: auth
  href: https://artifacts.apis.io/infor/scopes/infor-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/infor-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/infor
- group: start
  title: ''
  type: Portal
  url: https://www.infor.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.infor.com/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/infor-cloud/ion-api-sdk
- group: auth
  title: ''
  type: Authentication
  url: https://github.com/infor-cloud/ion-api-sdk
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.infor.com/en/about/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infor.com/en/about/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.infor.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.infor.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infor-cloud
- group: build
  title: ''
  type: SDKs
  url: https://github.com/infor-cloud/ion-api-sdk
- group: docs
  href: https://artifacts.apis.io/infor/json-schema/infor-m3-customer-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/infor-m3-customer-schema.json
- group: design
  href: https://artifacts.apis.io/infor/json-ld/infor-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/infor-context.jsonld
- group: docs
  href: https://artifacts.apis.io/infor/asyncapi/infor-ion-events-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/infor-ion-events-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/infor/llms/infor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infor-llms.txt
- group: build
  href: https://artifacts.apis.io/infor/packages/infor-packages.yml
  title: ''
  type: Packages
  url: packages/infor-packages.yml
- group: build
  href: https://artifacts.apis.io/infor/packages/infor-packages.yml
  title: ''
  type: SDKs
  url: packages/infor-packages.yml
- group: build
  href: https://artifacts.apis.io/infor/cli/infor-cli.yml
  title: ''
  type: CLI
  url: cli/infor-cli.yml
- group: design
  href: https://artifacts.apis.io/infor/components/infor-components.yml
  title: ''
  type: Components
  url: components/infor-components.yml
- group: agent
  href: https://artifacts.apis.io/infor/mcp/infor-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/infor-mcp.yml
- group: build
  href: https://artifacts.apis.io/infor/mcp/infor-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/infor-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/infor/conventions/infor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infor-conventions.yml
- group: design
  href: https://artifacts.apis.io/infor/errors/infor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/infor/lifecycle/infor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/infor-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/infor/lifecycle/infor-lifecycle.yml
  title: ''
  type: StatusPage
  url: lifecycle/infor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/infor/conformance/infor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infor-conformance.yml
- group: auth
  href: https://artifacts.apis.io/infor/conformance/infor-conformance.yml
  title: ''
  type: Compliance
  url: conformance/infor-conformance.yml
- group: design
  href: https://artifacts.apis.io/infor/data-model/infor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infor-data-model.yml
- group: operate
  href: https://artifacts.apis.io/infor/changelog/infor-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/infor-changelog.yml
- group: agent
  href: https://artifacts.apis.io/infor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/infor/asyncapi/infor-ion-events-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/infor-ion-events-asyncapi.yml
- group: commercial
  href: https://artifacts.apis.io/infor/plans/infor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/infor/rate-limits/infor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/infor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/infor/finops/infor-finops.yml
  title: ''
  type: FinOps
  url: finops/infor-finops.yml
- group: design
  href: https://artifacts.apis.io/infor/rules/infor-jsonschema-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/infor-jsonschema-spectral-rules.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.infor.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.infor.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.infor.com/tutorials
- group: operate
  title: ''
  type: Support
  url: https://www.infor.com/customer-success/support
- group: operate
  title: ''
  type: Community
  url: https://community.infor.com/categories/developer
- group: start
  title: ''
  type: Login
  url: https://concierge.infor.com
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.infor.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.infor.com/
- group: commercial
  href: https://artifacts.apis.io/infor/terms/infor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/infor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/infor/privacy/infor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/infor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/infor/compliance/infor-compliance.yml
  title: ''
  type: Attestations
  url: compliance/infor-compliance.yml
- group: other
  href: https://artifacts.apis.io/infor/eligibility/infor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/infor-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/infor/ai-preferences/infor-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/infor-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/infor/data-license/infor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/infor-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/infor-cloud/infor-industry-ai-for-claude
created: '2026-04-28'
description: Infor provides industry-specific cloud ERP platforms including CloudSuite Industrial (M3), CloudSuite Financials, and Infor LN. The Infor ION API Gateway enables OAuth 2.0-based integration across Infor applications and third-party systems. SDKs are available via the infor-cloud GitHub organization for Java, .NET, Go, and HTML5 development.
finops:
- has_sources: true
  method: derived
  name: Infor Finops
  primary_unit: ''
  service_category: ''
  slug: infor-finops
  template: true
image: https://www.infor.com/logo-infor.png
json_schemas:
- name: Infor M3 Customer
  property_count: 22
  slug: infor-m3-customer
jsonld:
- class_count: 22
  name: Infor Context
  property_count: 6
  slug: infor-context
layout: provider
modified: '2026-09-16'
name: Infor
nav: Providers
network: true
overview: 'Infor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Contents API, ICUA API, Languages API, and 12 more. Tagged areas include ERP, Manufacturing, Supply Chain, Cloud, and Integration.


  The Infor catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Infor''s developer surface includes pricing, authentication, developer portal, documentation, engineering blog, CLI, changelog, and 52 more developer resources.'
plans:
- name: Infor Plans Pricing
  plan_count: 1
  slug: infor-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 1
  name: Infor Rate Limits
  slug: infor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Infor — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: infor-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Infor — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: infor-jsonschema-spectral-rules
scopes:
- name: Infor Scopes
  scope_count: 0
  slug: infor-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 72.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.28
      facet: regulatory
      mean: 15.1
      score: 37.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 68.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.98
  coverage:
    artifact_dirs: 44
    catalog_earned: 65.5
    catalog_earned_first_party: 16.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 63.1
    developer_ergonomics: 83.1
    discoverability: 73.2
    operational_transparency: 59.5
  previous_composite: 72.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/infor/infor-2026-06-20T183339.png
security:
- kind: authentication
  name: Infor Authentication
  slug: infor-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Infor Domain Security
  slug: infor-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Infor Trust Center
  slug: infor-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, FedRAMP, GDPR
skill_count: 2
skills:
- name: infor-call-m3-business-api
  slug: infor-call-m3-business-api
  url: https://artifacts.apis.io/infor/skills/infor-call-m3-business-api.md
- name: infor-read-ion-documents
  slug: infor-read-ion-documents
  url: https://artifacts.apis.io/infor/skills/infor-read-ion-documents.md
slug: infor
tags:
- ERP
- Manufacturing
- Supply Chain
- Cloud
- Integration
website: https://www.infor.com/
---
