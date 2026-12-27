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
    pagination_ratio: false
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
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Salesforce Flow Agentic Access
  operation_count: 10
  slug: salesforce-flow-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- description: Tooling API endpoints for managing Flow definitions and metadata. Supports deployment, retrieval, and management of Flow versions.
  name: Salesforce Tooling API (Flow)
  slug: salesforce-tooling-api-flow
- description: API for executing and managing Flow interviews (instances). Provides endpoints to start, resume, pause, and monitor flow execution state.
  name: Salesforce Flow Interviews API
  slug: salesforce-flow-interviews-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Operations for managing Flow metadata and definitions
  name: Salesforce Flow Definitions API
  phrasing_intents:
  - id: listFlows
    intent: List Flow definitions in the org
    question: Which Flow definitions exist in my Salesforce org?
  - id: getFlow
    intent: Get a Flow definition
    question: What metadata does a specific flow definition have?
  - id: updateFlow
    intent: Update a Flow definition's metadata
    question: Can I deactivate a flow without deleting it?
  - id: queryFlows
    intent: Query Flow and Interview records with SOQL
    question: Can I run a custom SOQL query on flows and interviews?
  phrasing_ops: 4
  slug: salesforce-flow-flow-definitions-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Operations for executing and managing Flow interviews
  name: Salesforce Flow Interviews API
  phrasing_intents:
  - id: createFlowInterview
    intent: Start a Flow interview
    question: How do I kick off a Flow interview with input variables?
  - id: getFlowInterview
    intent: Get a Flow interview's status and output
    question: What is the current status of a Flow interview?
  - id: deleteFlowInterview
    intent: Delete a Flow interview
    question: How do I clean up a paused Flow interview?
  phrasing_ops: 3
  slug: salesforce-flow-flow-interviews-api
- baseURL: https://yourInstance.salesforce.com/services/data/v59.0
  baseurl_source: declared
  description: Operations for triggering invocable flows as actions
  name: Salesforce Flow Invocable Actions API
  phrasing_intents:
  - id: listInvocableFlows
    intent: List invocable flows
    question: Which flows can I call as invocable actions?
  - id: getInvocableFlowMetadata
    intent: Get an invocable flow's input and output variables
    question: What inputs and outputs does a particular invocable flow have?
  - id: invokeFlow
    intent: Invoke an invocable flow
    question: How do I run a flow as an invocable action?
  phrasing_ops: 3
  slug: salesforce-flow-invocable-actions-api
artifact_total: 28
collections:
- collection_type: postman
  name: Salesforce Flow REST Flow Definitions API
  slug: postman-salesforce-flow-flow-definitions-api
- collection_type: postman
  name: Salesforce Flow REST Flow Definitions Flow Interviews API
  slug: postman-salesforce-flow-flow-interviews-api
- collection_type: postman
  name: Salesforce Flow REST Flow Definitions Invocable Actions API
  slug: postman-salesforce-flow-invocable-actions-api
- collection_type: open
  name: Salesforce Flow REST Flow Definitions API
  slug: open-salesforce-flow-flow-definitions-api
- collection_type: open
  name: Salesforce Flow REST Flow Definitions Flow Interviews API
  slug: open-salesforce-flow-flow-interviews-api
- collection_type: open
  name: Salesforce Flow REST Flow Definitions Invocable Actions API
  slug: open-salesforce-flow-invocable-actions-api
- collection_type: open
  name: Salesforce Flow REST API
  slug: open-salesforce-flow-rest-api
common:
- group: commercial
  href: https://artifacts.apis.io/salesforce-flow/plans/salesforce-flow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salesforce-flow-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/salesforce-flow/finops/salesforce-flow-finops.yml
  title: ''
  type: FinOps
  url: finops/salesforce-flow-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.salesforce.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/salesforce-flow/overview
- group: agent
  href: https://artifacts.apis.io/salesforce-flow/agentic-access/salesforce-flow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salesforce-flow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-flow/security/salesforce-flow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salesforce-flow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-flow/authentication/salesforce-flow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salesforce-flow-authentication.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-flow/scopes/salesforce-flow-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/salesforce-flow-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.salesforce.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://trailhead.salesforce.com/content/learn/modules/flow-builder
- group: auth
  title: ''
  type: Authentication
  url: https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/intro_oauth_and_connected_apps.htm
- group: operate
  title: ''
  type: RateLimits
  url: https://developer.salesforce.com/docs/atlas.en-us.salesforce_app_limits_cheatsheet.meta/salesforce_app_limits_cheatsheet/salesforce_app_limits_platform_api.htm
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
- group: docs
  title: ''
  type: Documentation
  url: https://developer.salesforce.com/docs/atlas.en-us.flow.meta/flow/
- group: learn
  title: ''
  type: Trailhead Learning
  url: https://trailhead.salesforce.com/content/learn/modules/flow-builder
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/salesforce
- group: design
  href: https://artifacts.apis.io/salesforce-flow/rules/salesforce-flow-rules.yml
  title: ''
  type: SpectralRules
  url: rules/salesforce-flow-rules.yml
- group: docs
  href: https://artifacts.apis.io/salesforce-flow/json-schema/salesforce-flow-flow-definition-schema.json
  title: Flow Definition Schema
  type: JSONSchema
  url: json-schema/salesforce-flow-flow-definition-schema.json
- group: docs
  href: https://artifacts.apis.io/salesforce-flow/json-schema/salesforce-flow-flow-interview-schema.json
  title: Flow Interview Schema
  type: JSONSchema
  url: json-schema/salesforce-flow-flow-interview-schema.json
- group: design
  href: https://artifacts.apis.io/salesforce-flow/json-ld/salesforce-flow-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/salesforce-flow-context.jsonld
- group: design
  href: https://artifacts.apis.io/salesforce-flow/vocabulary/salesforce-flow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/salesforce-flow-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://developer.salesforce.com/blogs/feed
- group: other
  href: https://artifacts.apis.io/salesforce-flow/privacy/salesforce-flow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/salesforce-flow-privacy-policy.yml
created: 2024-01-15 00:00:00+00:00
description: The Salesforce Flow API enables developers to interact with and manage Salesforce Flow automation processes programmatically. This includes creating, updating, querying, and executing flows within Salesforce using the REST API, Tooling API, and Invocable Actions framework.
examples:
- key_count: 7
  name: Salesforce Flow Invoke Flow Example
  slug: salesforce-flow-invoke-flow-example
- key_count: 7
  name: Salesforce Flow List Flows Example
  slug: salesforce-flow-list-flows-example
finops:
- has_sources: true
  method: derived
  name: Salesforce Flow Finops
  primary_unit: user
  service_category: ''
  slug: salesforce-flow-finops
  template: false
json_schemas:
- name: Salesforce Flow Definition
  property_count: 12
  slug: salesforce-flow-flow-definition
- name: Salesforce Flow Interview
  property_count: 11
  slug: salesforce-flow-flow-interview
json_structures:
- name: Salesforce Flow Flow Definition Structure
  property_count: 0
  slug: salesforce-flow-flow-definition-structure
jsonld:
- class_count: 0
  name: Salesforce Flow Context
  property_count: 23
  slug: salesforce-flow-context
layout: provider
modified: '2026-09-16'
name: Salesforce Flow
nav: Providers
network: true
overview: 'Salesforce Flow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Definitions API, Interviews API, Invocable Actions API, and 2 more. Tagged areas include Automation, Business Process, CRM, Flow, and Process Builder.


  The Salesforce Flow catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Salesforce Flow''s developer surface includes authentication, developer portal, getting-started guide, documentation, engineering blog, and 20 more developer resources.'
plans:
- name: Salesforce Flow Plans Pricing
  plan_count: 8
  slug: salesforce-flow-plans-pricing
- name: Salesforce Flow Price Estimates
  plan_count: 0
  slug: salesforce-flow-price-estimates
random_paper: 28
rate_limits:
- limit_count: 1
  name: Salesforce Flow Rate Limits
  slug: salesforce-flow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Salesforce Flow — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: salesforce-flow-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 10
  extends: []
  name: Salesforce Flow API Rules
  rule_count: 10
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 4
  slug: salesforce-flow-rules
scopes:
- name: Salesforce Flow Scopes
  scope_count: 2
  slug: salesforce-flow-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 47.1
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
    base: 45.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.14
  coverage:
    artifact_dirs: 27
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 23.5
    contract_quality: 65.0
    developer_ergonomics: 33.7
    discoverability: 69.6
    operational_transparency: 16.7
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
screenshot: https://apis.io/screenshots/salesforce-flow/salesforce-flow-2026-06-20T193348.png
security:
- kind: authentication
  name: Salesforce Flow Authentication
  slug: salesforce-flow-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Salesforce Flow Domain Security
  slug: salesforce-flow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: salesforce-flow
tags:
- Automation
- Business Process
- CRM
- Flow
- Process Builder
- Salesforce
- Workflows
website: https://www.salesforce.com/
---
