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
    delegated_identity: documented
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Salesforce Knowledge Management Agentic Access
  operation_count: 11
  slug: salesforce-knowledge-management-agentic-access
  summary_line: 11 operations · 4 acting
api_count: 1
apis:
- description: SOAP API for managing knowledge articles with enterprise integration.
  name: Salesforce Knowledge SOAP API
  slug: salesforce-knowledge-soap-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0/support
  baseurl_source: declared
  description: Knowledge article management operations
  name: Salesforce Knowledge Management Articles API
  phrasing_intents:
  - id: listKnowledgeArticles
    intent: List knowledge articles in the org
    question: Which knowledge articles exist in our org?
  - id: getKnowledgeArticle
    intent: Get a knowledge article's metadata
    question: What is the publication status and version of a knowledge article?
  - id: searchKnowledgeArticles
    intent: Search knowledge articles by channel or category
    question: Which help articles are visible on the public site or community channel?
  - id: getKnowledgeArticleDetail
    intent: Get a knowledge article's full content
    question: Where do I read the full body of a knowledge article?
  - id: createKnowledgeArticle
    intent: Create a knowledge article draft
    question: How do I create a new knowledge article draft?
  - id: updateKnowledgeArticle
    intent: Update a knowledge article version
    question: Can I edit a published knowledge article?
  - id: deleteKnowledgeArticle
    intent: Delete a knowledge article version
    question: Can I delete a published knowledge article?
  - id: publishKnowledgeArticles
    intent: Publish knowledge articles
    question: How do I make knowledge articles visible to customers?
  phrasing_ops: 8
  slug: salesforce-knowledge-management-articles-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0/support
  baseurl_source: declared
  description: Data category management for knowledge articles
  name: Salesforce Knowledge Management Categories API
  phrasing_intents:
  - id: listDataCategoryGroups
    intent: List data category groups
    question: Which data category groups are available for categorizing knowledge articles?
  - id: listDataCategories
    intent: List categories in a data category group
    question: What categories are in a data category group?
  phrasing_ops: 2
  slug: salesforce-knowledge-management-categories-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0/support
  baseurl_source: declared
  description: Knowledge article search operations
  name: Salesforce Knowledge Management Search API
  phrasing_intents:
  - id: searchKnowledgeArticles
    intent: Search knowledge articles
    question: How do I search knowledge articles for my support community?
  phrasing_ops: 1
  slug: salesforce-knowledge-management-search-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0/support
  baseurl_source: declared
  description: Article suggestion operations for cases and communities
  name: Salesforce Knowledge Management Suggestions API
  phrasing_intents:
  - id: getSuggestedArticles
    intent: Suggest knowledge articles for a case
    question: Can I get suggested knowledge articles for a case subject?
  phrasing_ops: 1
  slug: salesforce-knowledge-management-suggestions-api
artifact_total: 30
collections:
- collection_type: postman
  name: Salesforce Knowledge Management REST Articles API
  slug: postman-salesforce-knowledge-management-articles-api
- collection_type: postman
  name: Salesforce Knowledge Management REST Articles Categories API
  slug: postman-salesforce-knowledge-management-categories-api
- collection_type: postman
  name: Salesforce Knowledge Management REST Articles Search API
  slug: postman-salesforce-knowledge-management-search-api
- collection_type: postman
  name: Salesforce Knowledge Management REST Articles Suggestions API
  slug: postman-salesforce-knowledge-management-suggestions-api
- collection_type: open
  name: Salesforce Knowledge Management REST Articles API
  slug: open-salesforce-knowledge-management-articles-api
- collection_type: open
  name: Salesforce Knowledge Management REST Articles Categories API
  slug: open-salesforce-knowledge-management-categories-api
- collection_type: open
  name: Salesforce Knowledge Management REST API
  slug: open-salesforce-knowledge-management-rest-api
- collection_type: open
  name: Salesforce Knowledge Management REST Articles Search API
  slug: open-salesforce-knowledge-management-search-api
- collection_type: open
  name: Salesforce Knowledge Management REST Articles Suggestions API
  slug: open-salesforce-knowledge-management-suggestions-api
common:
- group: commercial
  href: https://artifacts.apis.io/salesforce-knowledge-management/plans/salesforce-knowledge-management-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salesforce-knowledge-management-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/salesforce-knowledge-management/capabilities/salesforce-knowledge-management-capability-edges.yml
  title: Salesforce Knowledge Management Business Capability Map
  type: CapabilityMap
  url: capabilities/salesforce-knowledge-management-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.salesforce.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/salesforce-knowledge-management/overview
- group: agent
  href: https://artifacts.apis.io/salesforce-knowledge-management/agentic-access/salesforce-knowledge-management-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salesforce-knowledge-management-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-knowledge-management/security/salesforce-knowledge-management-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salesforce-knowledge-management-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-knowledge-management/authentication/salesforce-knowledge-management-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salesforce-knowledge-management-authentication.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-knowledge-management/scopes/salesforce-knowledge-management-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/salesforce-knowledge-management-scopes.yml
- group: company
  title: ''
  type: Blog
  url: https://developer.salesforce.com/blogs/feed
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.salesforce.com/docs/atlas.en-us.knowledge_dev.meta/knowledge_dev/knowledge_development_intro.htm
- group: auth
  title: ''
  type: Authentication
  url: https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/intro_oauth_and_connected_apps.htm
- group: operate
  title: ''
  type: RateLimits
  url: https://developer.salesforce.com/docs/atlas.en-us.salesforce_app_limits_cheatsheet.meta/salesforce_app_limits_cheatsheet/salesforce_app_limits_platform_api.htm
- group: build
  title: ''
  type: SDKs
  url: https://developer.salesforce.com/tools/sdks
- group: operate
  title: ''
  type: StatusPage
  url: https://status.salesforce.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salesforce.com/company/legal/agreements/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesforce.com/company/privacy/
- group: learn
  title: ''
  type: Trailhead Learning
  url: https://trailhead.salesforce.com/en/content/learn/modules/knowledge-basics
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/salesforce
- group: design
  href: https://artifacts.apis.io/salesforce-knowledge-management/rules/salesforce-knowledge-management-rules.yml
  title: ''
  type: SpectralRules
  url: rules/salesforce-knowledge-management-rules.yml
- group: docs
  href: https://artifacts.apis.io/salesforce-knowledge-management/json-schema/salesforce-knowledge-management-article-schema.json
  title: Knowledge Article Schema
  type: JSONSchema
  url: json-schema/salesforce-knowledge-management-article-schema.json
- group: docs
  href: https://artifacts.apis.io/salesforce-knowledge-management/json-schema/salesforce-knowledge-management-category-schema.json
  title: Knowledge Category Schema
  type: JSONSchema
  url: json-schema/salesforce-knowledge-management-category-schema.json
- group: design
  href: https://artifacts.apis.io/salesforce-knowledge-management/json-ld/salesforce-knowledge-management-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/salesforce-knowledge-management-context.jsonld
- group: design
  href: https://artifacts.apis.io/salesforce-knowledge-management/vocabulary/salesforce-knowledge-management-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/salesforce-knowledge-management-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/salesforce-knowledge-management/privacy/salesforce-knowledge-management-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/salesforce-knowledge-management-privacy-policy.yml
created: '2024'
description: API for managing knowledge articles, categories, and data in Salesforce Knowledge. Enables creating, reading, updating, publishing, and archiving knowledge articles for customer self-service and agent-assisted support scenarios across multiple channels including internal app, public knowledge base, and customer portals.
examples:
- key_count: 7
  name: Salesforce Knowledge Management Create Article Example
  slug: salesforce-knowledge-management-create-article-example
- key_count: 7
  name: Salesforce Knowledge Management Search Articles Example
  slug: salesforce-knowledge-management-search-articles-example
finops:
- has_sources: true
  method: derived
  name: Salesforce Knowledge Management Finops
  primary_unit: user
  service_category: ''
  slug: salesforce-knowledge-management-finops
  template: false
image: https://www.salesforce.com/content/dam/web/en_us/www/images/sf-logo.svg
json_schemas:
- name: Salesforce Knowledge Article
  property_count: 17
  slug: salesforce-knowledge-management-article
- name: Salesforce Knowledge Data Category
  property_count: 4
  slug: salesforce-knowledge-management-category
json_structures:
- name: Salesforce Knowledge Management Article Structure
  property_count: 0
  slug: salesforce-knowledge-management-article-structure
jsonld:
- class_count: 0
  name: Salesforce Knowledge Management Context
  property_count: 18
  slug: salesforce-knowledge-management-context
layout: provider
modified: '2026-05-19'
name: Salesforce Knowledge Management
nav: Providers
network: true
overview: 'Salesforce Knowledge Management publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Articles API, Categories API, Search API, and 2 more. Tagged areas include Articles, CRM, Customer Service, Documentation, and Knowledge Management.


  The Salesforce Knowledge Management catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Salesforce Knowledge Management''s developer surface includes authentication, engineering blog, getting-started guide, and 21 more developer resources.'
plans:
- name: Salesforce Knowledge Management Plans Pricing
  plan_count: 8
  slug: salesforce-knowledge-management-plans-pricing
- name: Salesforce Knowledge Management Price Estimates
  plan_count: 0
  slug: salesforce-knowledge-management-price-estimates
random_paper: 6
rate_limits:
- limit_count: 5
  name: Salesforce Knowledge Management Rate Limits
  slug: salesforce-knowledge-management-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Salesforce Knowledge Management — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: salesforce-knowledge-management-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 9
  extends: []
  name: Salesforce Knowledge Management API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 4
  slug: salesforce-knowledge-management-rules
scopes:
- name: Salesforce Knowledge Management Scopes
  scope_count: 2
  slug: salesforce-knowledge-management-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.18
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.8
    catalog_earned_first_party: 12.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 23.5
    contract_quality: 63.1
    developer_ergonomics: 43.0
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 49.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/salesforce-knowledge-management/salesforce-knowledge-management-2026-06-20T193346.png
security:
- kind: authentication
  name: Salesforce Knowledge Management Authentication
  slug: salesforce-knowledge-management-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Salesforce Knowledge Management Domain Security
  slug: salesforce-knowledge-management-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: salesforce-knowledge-management
tags:
- Articles
- CRM
- Customer Service
- Documentation
- Knowledge Management
- Support
website: https://www.salesforce.com/
---
