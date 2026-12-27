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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: false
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
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: Actian Corporation Agentic Access
  operation_count: 29
  slug: actian-agentic-access
  summary_line: 29 operations · 18 acting · 1 human-in-the-loop
api_count: 6
apis:
- baseURL: https://api.vectorai.actian.com
  baseurl_source: declared
  description: Create, list, rotate, and delete access tokens.
  name: Actian Corporation Access Tokens API
  phrasing_intents:
  - id: create_access_token
    intent: Create an API key for VectorAI DB
    question: How do I generate a new API key for my VectorAI DB connection?
  - id: list_access_tokens
    intent: List all API keys
    question: Which API keys have been issued for my VectorAI DB?
  - id: delete_access_token
    intent: Delete an API key
    question: How do I revoke an API key that leaked?
  - id: rotate_access_token
    intent: Rotate an API key's raw token
    question: How do I rotate an API key so the old token stops working?
  phrasing_ops: 4
  slug: actian-access-tokens-api
- baseURL: https://api.vectorai.actian.com
  baseurl_source: declared
  description: Create and manage the admin user, login, and authentication settings.
  name: Actian Corporation Admin User API
  phrasing_intents:
  - id: create_admin_user
    intent: Create the built-in admin user
    question: How do I create the admin user on a fresh VectorAI server?
  - id: reset_admin_password
    intent: Reset the admin user's password
    question: How do I change the admin password after the server is running?
  - id: admin_login
    intent: Log in as the admin user
    question: How do I get an admin JWT to call other admin endpoints?
  - id: check_admin_exists
    intent: Check whether the admin user exists
    question: Has the admin user been created yet on my server?
  - id: set_auth_enabled
    intent: Enable or disable authentication enforcement
    question: How do I turn off authentication enforcement for testing?
  phrasing_ops: 5
  slug: actian-admin-user-api
- baseURL: https://api.vectorai.actian.com
  baseurl_source: declared
  description: Collection lifecycle management operations
  name: Actian Corporation Collections API
  phrasing_intents:
  - id: list_collections
    intent: List all collections
    question: Which vector collections exist in my VectorAI DB?
  - id: get_collection_info
    intent: Get a collection's details
    question: What vector dimension and distance metric does a collection use?
  - id: create_collection
    intent: Create a vector collection
    question: How do I create a collection for my vectors?
  - id: update_collection
    intent: Update a collection's settings
    question: Can I change the HNSW search settings of an existing collection?
  - id: delete_collection
    intent: Delete a collection permanently
    question: How do I delete a collection and all its vectors?
  - id: collection_exists
    intent: Check if a collection exists
    question: Does a collection with this name already exist?
  phrasing_ops: 6
  slug: actian-collections-api
- baseURL: https://api.vectorai.actian.com
  baseurl_source: declared
  description: Counting operations
  name: Actian Corporation Count API
  phrasing_intents:
  - id: count_points
    intent: Count points in a collection
    question: How many points are in a VectorAI collection?
  phrasing_ops: 1
  slug: actian-count-api
- baseURL: https://api.vectorai.actian.com
  baseurl_source: declared
  description: Filter construction and usage
  name: Actian Corporation Filters API
  phrasing_intents:
  - id: filter_examples
    intent: Get example filter expressions
    question: What filter expressions can I use to narrow search results?
  phrasing_ops: 1
  slug: actian-filters-api
- baseURL: https://api.vectorai.actian.com
  baseurl_source: declared
  description: Point data operations
  name: Actian Corporation Points API
  phrasing_intents:
  - id: upsert_points
    intent: Insert or update points in a collection
    question: How do I add new points to a VectorAI collection?
  - id: get_points
    intent: Get several points by ID
    question: How do I fetch multiple points from a collection by their IDs?
  - id: get_point
    intent: Get one point by ID
    question: How do I read a single point's vector and payload?
  - id: delete_points
    intent: Delete points from a collection
    question: How do I remove points from a collection by ID?
  - id: update_vectors
    intent: Replace vector data on existing points
    question: How do I re-embed content and update point vectors without touching the payload?
  - id: set_payload
    intent: Merge fields into a point's payload
    question: How do I add new fields to a point's payload without removing the existing ones?
  - id: overwrite_payload
    intent: Replace a point's payload entirely
    question: How do I wipe a point's payload and replace it with a new object?
  - id: delete_payload
    intent: Remove specific fields from a point's payload
    question: How do I drop certain fields from several points' payloads?
  phrasing_ops: 9
  slug: actian-points-api
- baseURL: https://api.vectorai.actian.com
  baseurl_source: declared
  description: Pagination and iteration
  name: Actian Corporation Scroll API
  phrasing_intents:
  - id: scroll_points
    intent: Paginate through all points in a collection
    question: How do I export every point from a VectorAI collection?
  phrasing_ops: 1
  slug: actian-scroll-api
- baseURL: https://api.vectorai.actian.com
  baseurl_source: declared
  description: Vector similarity search operations
  name: Actian Corporation Search API
  phrasing_intents:
  - id: search_points
    intent: Find similar vectors in a collection
    question: How do I find the most similar vectors to a query vector in a collection?
  - id: search_batch
    intent: Run several vector searches in one request
    question: Can I send many vector search queries in a single request?
  phrasing_ops: 2
  slug: actian-search-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/actian/capabilities/actian-capability-edges.yml
  title: Actian Corporation Business Capability Map
  type: CapabilityMap
  url: capabilities/actian-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/actian/agentic-access/actian-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/actian-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/actian/plans/actian-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/actian-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/actian/rules/actian-rules.yml
  title: ''
  type: Spectral
  url: rules/actian-rules.yml
- group: design
  href: https://artifacts.apis.io/actian/json-ld/actian-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/actian-context.jsonld
- group: design
  href: https://artifacts.apis.io/actian/vocabulary/actian-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/actian-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/actian/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/actian/data-model/actian-data-model.yml
  title: ''
  type: DataModel
  url: data-model/actian-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.actian.com/
- group: design
  href: https://artifacts.apis.io/actian/errors/actian-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/actian-problem-types.yml
- group: design
  href: https://artifacts.apis.io/actian/conformance/actian-conformance.yml
  title: ''
  type: Conformance
  url: conformance/actian-conformance.yml
- group: agent
  href: https://artifacts.apis.io/actian/llms/actian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/actian-llms.txt
- group: auth
  href: https://artifacts.apis.io/actian/well-known/actian-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/actian-security.txt
- group: agent
  href: https://artifacts.apis.io/actian/well-known/actian-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/actian-well-known.yml
- group: other
  href: https://artifacts.apis.io/actian/hosts/actian-hosts.yml
  title: ''
  type: Hosts
  url: hosts/actian-hosts.yml
- group: other
  href: https://artifacts.apis.io/actian/vendors/actian-vendors.yml
  title: ''
  type: Vendors
  url: vendors/actian-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.actian.com/company/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ActianCorp
- group: auth
  href: https://artifacts.apis.io/actian/authentication/actian-authentication.yml
  title: ''
  type: Authentication
  url: authentication/actian-authentication.yml
- group: auth
  href: https://artifacts.apis.io/actian/security/actian-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/actian-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/actian/security/actian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/actian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://actian.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.actian.com/developer/
- group: company
  title: ''
  type: Blog
  url: https://www.actian.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.actian.com/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.actian.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.actian.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.actian.com/contact
- group: docs
  title: ''
  type: Documentation
  url: https://www.actian.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://www.actian.com/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.actian.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/actian/workspace
- group: other
  href: https://artifacts.apis.io/actian/privacy/actian-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/actian-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/actian/terms/actian-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/actian-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/actian/eligibility/actian-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/actian-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/actian/data-license/actian-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/actian-data-license.yml
created: '2026-10-19'
description: Actian Corporation provides data management, integration, and analytics solutions, including the Actian Data Intelligence platform, AI-driven data observability, and enterprise databases. The company focuses on enabling AI-powered data insights, metadata governance, and real-time data anomaly detection for enterprises.
finops:
- has_sources: true
  method: derived
  name: Actian Corporation Finops
  primary_unit: subscription
  service_category: ''
  slug: actian-finops
  template: false
image: https://www.actian.com/wp-content/uploads/2024/02/actian-logo-thumbnail.png
jsonld:
- class_count: 5
  name: Actian Context
  property_count: 9
  slug: actian-context
layout: provider
modified: '2026-10-19'
name: Actian Corporation
nav: Providers
network: true
overview: 'Actian Corporation publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Access Tokens API, Admin User API, Collections API, and 5 more. Tagged areas include Company, Data, Integration, Analytics, and Artificial Intelligence.


  The Actian Corporation catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Actian Corporation''s developer surface includes authentication, engineering blog, getting-started guide, pricing, support, documentation, API reference, and 29 more developer resources.'
plans:
- name: Actian Corporation Plans Pricing
  plan_count: 4
  slug: actian-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Actian Corporation API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 3
  slug: actian-rules
score:
  band: strong
  composite: 62.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.61
  coverage:
    artifact_dirs: 35
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 56.3
    developer_ergonomics: 59.9
    discoverability: 91.1
    operational_transparency: 14.3
  previous_composite: 62.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/actian/actian-2026-11-03T120215.png
security:
- kind: authentication
  name: Actian Corporation Authentication
  slug: actian-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Actian Corporation Domain Security
  slug: actian-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Actian Corporation Trust Center
  slug: actian-trust-center
  summary_line: HIPAA, GDPR
skill_count: 1
skills:
- name: actian-admin-user-setup
  slug: actian-admin-user-setup
  url: https://artifacts.apis.io/actian/skills/actian-admin-user-setup.md
slug: actian
tags:
- Company
- Data
- Integration
- Analytics
- Artificial Intelligence
- Enterprise
website: https://actian.com/
---
