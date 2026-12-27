---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    dynamic_client_registration: true
    error_semantics: verified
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
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Profit Rhino Agentic Access
  operation_count: 23
  slug: profit-rhino-agentic-access
  summary_line: 23 operations · 1 acting
api_count: 1
apis:
- baseURL: https://secure.profitrhino.com/api
  baseurl_source: declared
  description: The Auth API from Profit Rhino — 1 operation(s) for auth.
  name: Profit Rhino Auth API
  phrasing_intents:
  - id: Auth_POST_Login
    intent: Log in a user
    question: How do I log in a user with a username and password?
  phrasing_ops: 1
  slug: profit-rhino-auth-api
- baseURL: https://secure.profitrhino.com/api
  baseurl_source: declared
  description: The BusinessInformation API from Profit Rhino — 1 operation(s) for businessinformation.
  name: Profit Rhino Business Information API
  phrasing_intents:
  - id: BusinessInformation_GET_Get
    intent: Get a business type
    question: What details does ProfitRhino hold for a business type?
  phrasing_ops: 1
  slug: profit-rhino-businessinformation-api
- baseURL: https://secure.profitrhino.com/api
  baseurl_source: declared
  description: The Manufacturer API from Profit Rhino — 2 operation(s) for manufacturer.
  name: Profit Rhino Manufacturer API
  phrasing_intents:
  - id: Manufacturer_GET_getBrand
    intent: Search brands
    question: How do I find a brand by keyword?
  - id: Manufacturer_GET_getManufacturer
    intent: Search manufacturers
    question: How do I find a manufacturer by keyword?
  phrasing_ops: 2
  slug: profit-rhino-manufacturer-api
- baseURL: https://secure.profitrhino.com/api
  baseurl_source: declared
  description: The OptionBoard API from Profit Rhino — 2 operation(s) for optionboard.
  name: Profit Rhino Option Board API
  phrasing_intents:
  - id: OptionBoard_GET_Get
    intent: Get an option mask
    question: How do I look up one option mask by its ID?
  - id: OptionBoard_GET_GetAll
    intent: Search option masks
    question: How do I find option masks that match a keyword?
  phrasing_ops: 2
  slug: profit-rhino-optionboard-api
- baseURL: https://secure.profitrhino.com/api
  baseurl_source: declared
  description: The PartCategory API from Profit Rhino — 5 operation(s) for partcategory.
  name: Profit Rhino Part Category API
  phrasing_intents:
  - id: PartCategory_GET_GetAll
    intent: List part categories
    question: What part categories exist in ProfitRhino?
  - id: PartCategory_GET_Get
    intent: Get a part category
    question: How do I look up one part category by id?
  - id: PartCategory_GET_GetAllProducLines
    intent: List product lines in a part category
    question: Which product lines belong to a given part category?
  - id: PartCategory_GET_GetProducLine
    intent: Get a product line
    question: How do I fetch one product line by id?
  - id: PartCategory_GET_GetAllProducLine
    intent: List product lines
    question: Which product lines are defined in the system?
  phrasing_ops: 5
  slug: profit-rhino-partcategory-api
- baseURL: https://secure.profitrhino.com/api
  baseurl_source: declared
  description: The Parts API from Profit Rhino — 4 operation(s) for parts.
  name: Profit Rhino Parts API
  phrasing_intents:
  - id: Parts_GET_Get
    intent: Get a part
    question: How do I look up one part by its ID?
  - id: Parts_GET_GetPartTasks
    intent: List a part's task assignments
    question: Which tasks are assigned to a given part?
  - id: Parts_GET_GetPartVendors
    intent: List a part's vendors
    question: Who supplies a particular part?
  - id: Parts_GET_Partbyproductline
    intent: List parts of a product line
    question: What parts belong to a product line?
  phrasing_ops: 4
  slug: profit-rhino-parts-api
- baseURL: https://secure.profitrhino.com/api
  baseurl_source: declared
  description: The PartsMarkup API from Profit Rhino — 1 operation(s) for partsmarkup.
  name: Profit Rhino Parts Markup API
  phrasing_intents:
  - id: PartsMarkup_GET_GetAllMarkups
    intent: List all parts markups for an account
    question: What parts markups are set up on my Profit Rhino account?
  phrasing_ops: 1
  slug: profit-rhino-partsmarkup-api
- baseURL: https://secure.profitrhino.com/api
  baseurl_source: declared
  description: The TaskCategory API from Profit Rhino — 3 operation(s) for taskcategory.
  name: Profit Rhino Task Category API
  phrasing_intents:
  - id: TaskCategory_GET_Categories
    intent: List task categories
    question: What task categories exist in ProfitRhino?
  - id: TaskCategory_GET_GetCategory
    intent: Get a task category
    question: How do I look up one task category by ID?
  - id: TaskCategory_GET_GetAllSubCategories
    intent: List subcategories of a category
    question: Which categories sit under a parent category?
  phrasing_ops: 3
  slug: profit-rhino-taskcategory-api
- baseURL: https://secure.profitrhino.com/api
  baseurl_source: declared
  description: The Tasks API from Profit Rhino — 2 operation(s) for tasks.
  name: Profit Rhino Tasks API
  phrasing_intents:
  - id: Tasks_GET_GetAll
    intent: List tasks in a category
    question: What tasks are in a particular category?
  - id: Tasks_GET_GetAllTasks
    intent: List all tasks
    question: Which tasks exist across the whole system?
  phrasing_ops: 2
  slug: profit-rhino-tasks-api
- baseURL: https://secure.profitrhino.com/api
  baseurl_source: declared
  description: The Vendors API from Profit Rhino — 2 operation(s) for vendors.
  name: Profit Rhino Vendors API
  phrasing_intents:
  - id: Vendors_GET_GetAll
    intent: List vendors
    question: Which vendors are in my ProfitRhino account?
  - id: Vendors_GET_Get
    intent: Get a vendor
    question: How do I look up one vendor by ID?
  phrasing_ops: 2
  slug: profit-rhino-vendors-api
artifact_total: 43
common:
- group: other
  href: https://artifacts.apis.io/profit-rhino/capabilities/profit-rhino-capability-edges.yml
  title: Profit Rhino Business Capability Map
  type: CapabilityMap
  url: capabilities/profit-rhino-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/profit-rhino/agentic-access/profit-rhino-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/profit-rhino-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/profit-rhino/plans/profit-rhino-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/profit-rhino-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/profit-rhino/rules/profit-rhino-rules.yml
  title: ''
  type: Spectral
  url: rules/profit-rhino-rules.yml
- group: design
  href: https://artifacts.apis.io/profit-rhino/json-ld/profit-rhino-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/profit-rhino-context.jsonld
- group: design
  href: https://artifacts.apis.io/profit-rhino/vocabulary/profit-rhino-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/profit-rhino-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/profit-rhino/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/profit-rhino/data-model/profit-rhino-data-model.yml
  title: ''
  type: DataModel
  url: data-model/profit-rhino-data-model.yml
- group: auth
  href: https://artifacts.apis.io/profit-rhino/authentication/profit-rhino-authentication.yml
  title: ''
  type: Authentication
  url: authentication/profit-rhino-authentication.yml
- group: design
  href: https://artifacts.apis.io/profit-rhino/errors/profit-rhino-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/profit-rhino-problem-types.yml
- group: design
  href: https://artifacts.apis.io/profit-rhino/conformance/profit-rhino-conformance.yml
  title: ''
  type: Conformance
  url: conformance/profit-rhino-conformance.yml
- group: agent
  href: https://artifacts.apis.io/profit-rhino/llms/profit-rhino-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/profit-rhino-llms.txt
- group: auth
  href: https://artifacts.apis.io/profit-rhino/well-known/profit-rhino-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/profit-rhino-support-security.txt
- group: agent
  href: https://artifacts.apis.io/profit-rhino/well-known/profit-rhino-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/profit-rhino-well-known.yml
- group: other
  href: https://artifacts.apis.io/profit-rhino/hosts/profit-rhino-hosts.yml
  title: ''
  type: Hosts
  url: hosts/profit-rhino-hosts.yml
- group: other
  href: https://artifacts.apis.io/profit-rhino/vendors/profit-rhino-vendors.yml
  title: ''
  type: Vendors
  url: vendors/profit-rhino-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://profitrhino.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://profitrhino.com/privacy-policy/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.profitrhino.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.profitrhino.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/profit-rhino/security/profit-rhino-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/profit-rhino-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://profitrhino.com/
- group: docs
  title: ''
  type: Documentation
  url: https://profitrhino.com/products/
- group: commercial
  title: ''
  type: Pricing
  url: https://profitrhino.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://support.profitrhino.com/
- group: company
  title: ''
  type: Blog
  url: https://profitrhino.com/blog/
- group: commercial
  href: https://artifacts.apis.io/profit-rhino/terms/profit-rhino-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/profit-rhino-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/profit-rhino/privacy/profit-rhino-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/profit-rhino-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/profit-rhino/eligibility/profit-rhino-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/profit-rhino-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/profit-rhino/ai-preferences/profit-rhino-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/profit-rhino-ai-preferences.yml
created: '2026-10-28'
description: Profit Rhino is a flat‑rate service platform that partners with Callahan Roach, the pioneer of flat‑rate pricing in the HVAC industry. Founded in 2019, the platform provides contractors with tools to simplify quoting, increase profitability, and streamline operations. By integrating Callahan Roach’s extensive flat‑rate guides—covering over 60 million repairs—and modern technology, Profit Rhino offers features such as SmartPrice, Integrate, and C.A.P to help residential trade professionals manage pricing, scheduling, and customer communication, reducing diagnostic fees and growing contractor businesses.
finops:
- has_sources: true
  method: derived
  name: Profit Rhino Finops
  primary_unit: subscription
  service_category: ''
  slug: profit-rhino-finops
  template: false
json_schemas:
- name: AuthModel
  property_count: 3
  slug: profit-rhino-auth-model
- name: PRResponse_BrandsModel_
  property_count: 3
  slug: profit-rhino-prresponse-brands-model
- name: PRResponse_BusinessInformationViewModelV2_
  property_count: 3
  slug: profit-rhino-prresponse-business-information-view-model-v2
- name: PRResponse_CategoriesModel_
  property_count: 3
  slug: profit-rhino-prresponse-categories-model
- name: PRResponse_List_VendorsViewModel_
  property_count: 3
  slug: profit-rhino-prresponse-list-vendors-view-model
- name: PRResponse_LoginModel_
  property_count: 3
  slug: profit-rhino-prresponse-login-model
- name: PRResponse_ManufacturersModel_
  property_count: 3
  slug: profit-rhino-prresponse-manufacturers-model
- name: PRResponse_OptionMaskModel_
  property_count: 3
  slug: profit-rhino-prresponse-option-mask-model
- name: PRResponse_optionmasksModel_
  property_count: 3
  slug: profit-rhino-prresponse-optionmasks-model
- name: PRResponse_PartCategoryProductLinesModel_
  property_count: 3
  slug: profit-rhino-prresponse-part-category-product-lines-model
- name: PRResponse_PartVendorsResultModel_
  property_count: 3
  slug: profit-rhino-prresponse-part-vendors-result-model
- name: PRResponse_PartsMarkupModel_
  property_count: 3
  slug: profit-rhino-prresponse-parts-markup-model
- name: PRResponse_ProductLineDescriptionModel_
  property_count: 3
  slug: profit-rhino-prresponse-product-line-description-model
- name: PRResponse_ProductLineDescriptionsModel_
  property_count: 3
  slug: profit-rhino-prresponse-product-line-descriptions-model
- name: PRResponse_TasksModel_
  property_count: 3
  slug: profit-rhino-prresponse-tasks-model
jsonld:
- class_count: 62
  name: Profit Rhino Context
  property_count: 159
  slug: profit-rhino-context
layout: provider
modified: '2026-10-28'
name: Profit Rhino
nav: Providers
network: true
overview: 'Profit Rhino publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Auth API, Business Information API, Manufacturer API, and 7 more. Tagged areas include Company, Flat-rate, Contractor, HVAC, and Software.


  The Profit Rhino catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Profit Rhino''s developer surface includes authentication, API reference, getting-started guide, documentation, pricing, support, engineering blog, and 23 more developer resources.'
plans:
- name: Profit Rhino Plans Pricing
  plan_count: 3
  slug: profit-rhino-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Profit Rhino API Rules
  rule_count: 12
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 0
  slug: profit-rhino-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.73
  coverage:
    artifact_dirs: 35
    catalog_earned: 75.0
    catalog_earned_first_party: 12.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 19.7
    contract_quality: 61.4
    developer_ergonomics: 43.5
    discoverability: 80.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/profit-rhino/profit-rhino-2026-11-03T141529.png
security:
- kind: authentication
  name: Profit Rhino Authentication
  slug: profit-rhino-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Profit Rhino Domain Security
  slug: profit-rhino-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 11
skills:
- name: '0'
  slug: '0'
  url: https://artifacts.apis.io/profit-rhino/skills/0.md
- name: auth
  slug: auth
  url: https://artifacts.apis.io/profit-rhino/skills/auth.md
- name: business-information
  slug: business-information
  url: https://artifacts.apis.io/profit-rhino/skills/business-information.md
- name: manufacturer
  slug: manufacturer
  url: https://artifacts.apis.io/profit-rhino/skills/manufacturer.md
- name: option-board
  slug: option-board
  url: https://artifacts.apis.io/profit-rhino/skills/option-board.md
- name: part-category
  slug: part-category
  url: https://artifacts.apis.io/profit-rhino/skills/part-category.md
- name: parts-markup
  slug: parts-markup
  url: https://artifacts.apis.io/profit-rhino/skills/parts-markup.md
- name: parts
  slug: parts
  url: https://artifacts.apis.io/profit-rhino/skills/parts.md
- name: task-category
  slug: task-category
  url: https://artifacts.apis.io/profit-rhino/skills/task-category.md
- name: tasks
  slug: tasks
  url: https://artifacts.apis.io/profit-rhino/skills/tasks.md
- name: vendors
  slug: vendors
  url: https://artifacts.apis.io/profit-rhino/skills/vendors.md
slug: profit-rhino
tags:
- Company
- Flat-rate
- Contractor
- HVAC
- Software
- Sales Tool
website: https://profitrhino.com/
---
