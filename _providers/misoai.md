---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: verified
    agentic_access: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 52.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.askmiso.com
  baseurl_source: declared
  description: 'Miso''s new Ask API is the next generation of question answering APIs. It is designed to provide accurate and concise answers to your questions based on your existing product documents. Ask API offers '
  name: miso.ai Ask APIs API
  phrasing_intents:
  - id: questions_v1_ask_questions_post
    intent: Ask a question and get a question ID
    question: How do I submit a question to Miso Ask and get a question ID back?
  - id: questions_answer_v1_ask_questions__question_id__answer_get
    intent: Get the answer to a submitted question
    question: Has my submitted question been answered yet?
  phrasing_ops: 2
  slug: misoai-ask-apis-api
- baseURL: https://api.askmiso.com
  baseurl_source: declared
  description: The Bulk API provides an efficient interface for making multiple Search / Recommendations / Q&A requests in one API call. These requests will be executed concurrently at the Miso side, and returned at
  name: miso.ai Bulk API
  phrasing_intents:
  - id: bulk_v1_bulk_post
    intent: Send a batch of requests
    question: How do I send many requests in one call?
  phrasing_ops: 1
  slug: misoai-bulk-api-api
- baseURL: https://api.askmiso.com
  baseurl_source: declared
  description: 'Miso''s experiment APIs let you do the A/B testing of your current result with Miso. ### Start an experiment in Dojo. Login to the [dojo](https://dojo.askmiso.com) platform. Create an experiment event '
  name: miso.ai Experiment APIs API
  phrasing_intents:
  - id: send_experiment_event_v1_experiments__experiment_id_or_slug__events_post
    intent: Record a user's interaction with an experiment
    question: How do I record a user's click or view in an experiment?
  phrasing_ops: 1
  slug: misoai-experiment-apis-api
- baseURL: https://api.askmiso.com
  baseurl_source: declared
  description: 'Miso’s Interaction APIs let you manage your Interaction records stored with Miso. ### Interaction records Your Interaction records tell Miso about user interactions with products and content on your s'
  name: miso.ai Interaction APIs API
  phrasing_intents:
  - id: interaction_upload_api_v1_interactions_post
    intent: Upload user interaction data
    question: How do I send user interactions so Miso can train its engines?
  - id: interaction_delete_api_v1_interactions_delete
    intent: Delete user interaction data
    question: How do I erase a user's interactions from Miso?
  phrasing_ops: 2
  slug: misoai-interaction-apis-api
- baseURL: https://api.askmiso.com
  baseurl_source: declared
  description: 'Miso''s Product / Content APIs let you upload, read, and delete Product / Content records that represent your site''s catalog. ### Product / Content records Miso analyzes your Product / Content records '
  name: miso.ai Product / Content APIs API
  phrasing_intents:
  - id: content_write_api_v1_products_post
    intent: Upload or replace product records
    question: How do I bulk insert or replace product records?
  - id: content_read_api_v1_products__product_id__get
    intent: Get a product's details
    question: What title and price does a product have?
  - id: content_delete_api_v1_products__product_id__delete
    intent: Delete one product
    question: Can I delete a single product by its product_id?
  - id: content_read_ids_api_v1_products__ids_get
    intent: List all product IDs
    question: Which product IDs are in the system?
  - id: content_bulk_delete_api_v1_products__delete_post
    intent: Delete many products at once
    question: Can I delete several products in one request?
  phrasing_ops: 5
  slug: misoai-product-content-apis-api
- baseURL: https://api.askmiso.com
  baseurl_source: declared
  description: APIs for recommending related products based on a given product.
  name: miso.ai Product Recommendations API
  phrasing_intents:
  - id: product_to_products_v1_recommendation_product_to_products_post
    intent: Recommend products similar to an anchor product
    question: How do I show related products on a product detail page?
  phrasing_ops: 1
  slug: misoai-product-recommendations-api
- baseURL: https://api.askmiso.com
  baseurl_source: declared
  description: The Q&A APIs API from miso.ai — 3 operation(s) for q&a apis.
  name: miso.ai Q&A APIs API
  phrasing_intents:
  - id: question_and_answer_v1_qa_question_answering_post
    intent: Answer a user's question from product HTML
    question: How does Miso find the answer to a user's question in product pages?
  - id: post_questions_v1_qa_questions_post
    intent: Replace the question bank
    question: How do I upload a new set of questions for autocomplete?
  - id: post_autocomplete_v1_qa_question_autocomplete_post
    intent: Suggest questions while typing
    question: How do I suggest questions as a user types?
  phrasing_ops: 3
  slug: misoai-q-a-apis-api
- baseURL: https://api.askmiso.com
  baseurl_source: declared
  description: The Search APIs API from miso.ai — 3 operation(s) for search apis.
  name: miso.ai Search APIs API
  phrasing_intents:
  - id: search_v1_search_search_post
    intent: Search products with typo correction and personalization
    question: How do I search my product catalog with typo correction and personalization?
  - id: autocomplete_v1_search_autocomplete_post
    intent: Get search autocompletions
    question: How do I build a typeahead search bar with Miso?
  - id: mget_v1_search_mget_post
    intent: Fetch products by product ID
    question: How do I fetch several products by their product IDs in one call?
  phrasing_ops: 3
  slug: misoai-search-apis-api
- baseURL: https://api.askmiso.com
  baseurl_source: declared
  description: 'Miso’s User APIs let you upload, read, and delete User records that tell Miso about your site’s unique users and visitors. ### User records User records specify relatively static attributes for a give'
  name: miso.ai User APIs API
  phrasing_intents:
  - id: user_write_api_v1_users_post
    intent: Upload a batch of user records
    question: How do I bulk insert new users into the dataset?
  - id: user_read_api_v1_users__user_id__get
    intent: Get a user's profile
    question: What age and city does a given user have?
  - id: user_delete_api_v1_users__user_id__delete
    intent: Delete a single user
    question: How do I remove one user from the dataset?
  - id: user_bulk_delete_api_v1_users__delete_post
    intent: Delete many users at once
    question: Can I delete a list of users in one request?
  phrasing_ops: 4
  slug: misoai-user-apis-api
- baseURL: https://api.askmiso.com
  baseurl_source: declared
  description: APIs for recommending products and content to users based on their interests.
  name: miso.ai User Recommendations API
  phrasing_intents:
  - id: user_to_products_v1_recommendation_user_to_products_post
    intent: Recommend products likely to convert a user
    question: Which products are most likely to convert a given user?
  - id: user_to_categories_v1_recommendation_user_to_categories_post
    intent: Recommend product categories and their products
    question: What product categories are most likely to convert a user?
  - id: user_to_attributes_v1_recommendation_user_to_attributes_post
    intent: Recommend values of a product attribute
    question: Which brand values are most likely to convert a user?
  - id: trending_items_v1_recommendation_user_to_trending_post
    intent: Recommend trending products a user might like
    question: What products are trending and likely to interest a user?
  phrasing_ops: 4
  slug: misoai-user-recommendations-api
artifact_total: 29
collections:
- collection_type: open
  name: Miso Ask APIs API
  slug: open-misoai-ask-apis-api
- collection_type: open
  name: Miso Ask APIs Bulk API API
  slug: open-misoai-bulk-api-api
- collection_type: open
  name: Miso Ask APIs Experiment APIs API
  slug: open-misoai-experiment-apis-api
- collection_type: open
  name: Miso Ask APIs Interaction APIs API
  slug: open-misoai-interaction-apis-api
- collection_type: open
  name: Miso Ask APIs Product / Content APIs API
  slug: open-misoai-product-content-apis-api
- collection_type: open
  name: Miso Ask APIs Product Recommendations API
  slug: open-misoai-product-recommendations-api
- collection_type: open
  name: Miso Ask APIs Q&A APIs API
  slug: open-misoai-q-a-apis-api
- collection_type: open
  name: Miso Ask APIs Search APIs API
  slug: open-misoai-search-apis-api
- collection_type: open
  name: Miso Ask APIs User APIs API
  slug: open-misoai-user-apis-api
- collection_type: open
  name: Miso Ask APIs User Recommendations API
  slug: open-misoai-user-recommendations-api
common:
- group: agent
  href: https://artifacts.apis.io/misoai/mcp/misoai-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/misoai-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/misoai/plans/misoai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/misoai-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://miso.ai/blog/
- group: other
  href: https://artifacts.apis.io/misoai/capabilities/misoai-capability-edges.yml
  title: miso.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/misoai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/misoai/overlays/misoai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/misoai-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://miso.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.miso.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.miso.ai/api-reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.miso.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.miso.ai/introduction/getting-started
- group: start
  title: ''
  type: Quickstart
  url: https://docs.miso.ai/introduction/quickstart-ask
- group: auth
  href: https://artifacts.apis.io/misoai/authentication/misoai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/misoai-authentication.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.miso.ai/introduction/pricing
- group: start
  title: ''
  type: SignUp
  url: https://miso.ai/get-answers
- group: start
  title: ''
  type: Login
  url: https://dojo.miso.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://miso.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://miso.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://docs.miso.ai/support/faqs
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.miso.ai/support/answers-faqs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MisoAI
- group: start
  title: ''
  type: Sandbox
  url: https://dojo.miso.ai
- group: build
  href: https://artifacts.apis.io/misoai/packages/misoai-packages.yml
  title: ''
  type: SDKs
  url: packages/misoai-packages.yml
- group: build
  href: https://artifacts.apis.io/misoai/packages/misoai-packages.yml
  title: ''
  type: Packages
  url: packages/misoai-packages.yml
- group: agent
  href: https://artifacts.apis.io/misoai/llms/misoai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/misoai-llms.txt
- group: agent
  href: https://artifacts.apis.io/misoai/mcp/misoai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/misoai-mcp.yml
- group: design
  href: https://artifacts.apis.io/misoai/conventions/misoai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/misoai-conventions.yml
- group: design
  href: https://artifacts.apis.io/misoai/errors/misoai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/misoai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/misoai/lifecycle/misoai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/misoai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/misoai/conformance/misoai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/misoai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/misoai/security/misoai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/misoai-domain-security.yml
- group: design
  href: https://artifacts.apis.io/misoai/data-model/misoai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/misoai-data-model.yml
- group: design
  href: https://artifacts.apis.io/misoai/components/misoai-components.yml
  title: ''
  type: Components
  url: components/misoai-components.yml
- group: agent
  href: https://artifacts.apis.io/misoai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/misoai/terms/misoai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/misoai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/misoai/privacy/misoai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/misoai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/misoai/eligibility/misoai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/misoai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/misoai/ai-preferences/misoai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/misoai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/misoai/data-license/misoai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/misoai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/misoai/wikinews-mcp-plugin
created: '2026-07-17'
description: Miso (Miso Technologies, askmiso.com) is an AI personalization, search, and answers platform for publishers, media companies, and retailers. Miso trains machine-learning "Engines" on three data sets a site already has — its log of historical and real-time user interactions, its catalog of products/content, and its users — and exposes the output as REST APIs for personalized semantic search, typo-tolerant autocomplete, product and user recommendations, and an LLM-grounded Q&A / "Answers" experience that answers questions using only the customer's own content (reducing hallucination). The platform ships JavaScript (client + server), Python, and PHP SDKs, a WordPress plugin, embeddable Ask / Explore / Hybrid Search web modules, and the Dojo console for training engines and managing API keys and environments.
finops:
- has_sources: true
  method: derived
  name: miso.ai Finops
  primary_unit: ''
  service_category: ''
  slug: misoai-finops
  template: true
image: https://miso.ai/favicon.ico
layout: provider
modified: '2026-10-06'
name: miso.ai
nav: Providers
network: true
overview: 'miso.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Ask APIs API, Bulk API, Experiment APIs API, and 7 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, Search, and Recommendations.


  The miso.ai catalog on APIs.io includes 1 Spectral governance ruleset.


  miso.ai''s developer surface includes engineering blog, documentation, API reference, getting-started guide, quickstart, authentication, pricing, and 32 more developer resources.'
plans:
- name: miso.ai Plans Pricing
  plan_count: 1
  slug: misoai-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: miso.ai API Rules
  rule_count: 59
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 4
  slug: misoai-rules
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 49.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.78
  coverage:
    artifact_dirs: 38
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 59.0
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 50.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/misoai/misoai-2026-08-07T183747.png
security:
- kind: authentication
  name: miso.ai Authentication
  slug: misoai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: miso.ai Domain Security
  slug: misoai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Answer questions from your content (Ask)
  slug: misoai-ask-answers
  url: https://artifacts.apis.io/misoai/skills/misoai-ask-answers.md
- name: Ingest your catalog, users, and interactions
  slug: misoai-ingest-catalog
  url: https://artifacts.apis.io/misoai/skills/misoai-ingest-catalog.md
- name: Add personalized search and autocomplete
  slug: misoai-personalized-search
  url: https://artifacts.apis.io/misoai/skills/misoai-personalized-search.md
- name: Serve personalized recommendations
  slug: misoai-recommendations
  url: https://artifacts.apis.io/misoai/skills/misoai-recommendations.md
slug: misoai
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Search
- Recommendations
- Personalization
- Semantic Search
- LLM
- Question Answering
- Publishing
- Media
- Retail
- E-Commerce
- Developers
website: https://miso.ai/
---
