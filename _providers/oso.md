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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Oso Cloud Agentic Access
  operation_count: 20
  slug: oso-agentic-access
  summary_line: 20 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.osohq.com/api
  baseurl_source: declared
  description: The Centralized Authorization Data API from Oso Cloud — 6 operation(s) for centralized authorization data.
  name: Oso Cloud Centralized Authorization Data API
  phrasing_intents:
  - id: post_facts
    intent: Add a single fact
    question: How do I add one fact to the policy data?
  - id: delete_facts
    intent: Delete a single fact
    question: How do I remove one fact from the policy data?
  - id: post_bulk_load
    intent: Load many facts at once
    question: How do I load a large batch of facts in one request?
  - id: post_bulk_delete
    intent: Delete many facts in one transaction
    question: How do I remove a whole set of facts in a single transaction?
  - id: post_bulk
    intent: Replace facts in one atomic transaction
    question: How do I delete some facts and insert others in one atomic step?
  - id: post_batch
    intent: Batch delete and insert facts
    question: How do I delete and insert facts in one batch?
  - id: clear_data
    intent: Clear all policy data
    question: How do I wipe all facts from the policy data?
  phrasing_ops: 7
  slug: oso-centralized-authorization-data-api
- baseURL: https://api.osohq.com/api
  baseurl_source: declared
  description: The Check API API from Oso Cloud — 6 operation(s) for check api.
  name: Oso Cloud Check API
  phrasing_intents:
  - id: post_authorize
    intent: Check whether an actor can perform an action on a resource
    question: Can I check whether a user is allowed to edit a record?
  - id: post_authorize_resources
    intent: Check which resources an actor can act on
    question: Which resources of a given type can an actor perform an action on?
  - id: post_list
    intent: List resource IDs an actor can act on
    question: How do I list every record a user can edit?
  - id: post_actions
    intent: List actions an actor can perform on a resource
    question: What actions can a user take on a given record?
  - id: post_query
    intent: Query policy facts by pattern
    question: Can I query policy facts by a pattern instead of listing them?
  - id: post_evaluate_query
    intent: Evaluate a policy expression
    question: Can I evaluate a policy expression with constraints?
  phrasing_ops: 6
  slug: oso-check-api-api
- baseURL: https://api.osohq.com/api
  baseurl_source: declared
  description: The Local Check API API from Oso Cloud — 4 operation(s) for local check api.
  name: Oso Cloud Local Check API
  phrasing_intents:
  - id: post_actions_query
    intent: Check which actions an actor can perform
    question: Which actions can a given actor perform on my resources?
  - id: post_authorize_query
    intent: Check whether an actor can perform an action
    question: Can a user perform a given action on a resource?
  - id: post_list_query
    intent: List resources an actor can access
    question: Which resources can an actor see?
  - id: post_evaluate_query_local
    intent: Evaluate an arbitrary authorization question
    question: Can I answer a custom authorization question against my database?
  phrasing_ops: 4
  slug: oso-local-check-api-api
- baseURL: https://api.osohq.com/api
  baseurl_source: declared
  description: The Policy API from Oso Cloud — 2 operation(s) for policy.
  name: Oso Cloud Policy API
  phrasing_intents:
  - id: get_policy
    intent: Get the active policy
    question: What Polar code is currently active in Oso Cloud?
  - id: post_policy
    intent: Update the active policy
    question: How do I push new Polar code as the active policy?
  - id: get_policy_metadata
    intent: Get policy metadata
    question: What metadata is stored about the active policy?
  phrasing_ops: 3
  slug: oso-policy-api
artifact_total: 70
collections:
- collection_type: open
  name: Oso Cloud HTTP Centralized Authorization Data API
  slug: open-oso-centralized-authorization-data-api
- collection_type: open
  name: Oso Cloud HTTP Centralized Authorization Data Check API API
  slug: open-oso-check-api-api
- collection_type: open
  name: Oso Cloud HTTP Centralized Authorization Data Local Check API API
  slug: open-oso-local-check-api-api
- collection_type: open
  name: Oso Cloud HTTP Centralized Authorization Data Policy API
  slug: open-oso-policy-api
common:
- group: other
  href: https://artifacts.apis.io/oso/capabilities/oso-capability-edges.yml
  title: Oso Cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/oso-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/oso/agentic-access/oso-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oso-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/oso/security/oso-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/oso-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/oso/security/oso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oso-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oso/authentication/oso-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oso-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.osohq.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.osohq.com/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/osohq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/osohq
- group: company
  title: ''
  type: Blog
  url: https://www.osohq.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.osohq.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://oso.statuspage.io/
- group: other
  title: ''
  type: X
  url: https://x.com/osohq
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.osohq.com/docs/changelog/whats-new
- group: commercial
  href: https://artifacts.apis.io/oso/plans/oso-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oso-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oso/rate-limits/oso-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oso-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oso/finops/oso-finops.yml
  title: ''
  type: FinOps
  url: finops/oso-finops.yml
- group: other
  href: https://artifacts.apis.io/oso/compliance/oso-compliance.yml
  title: ''
  type: Attestations
  url: compliance/oso-compliance.yml
created: '2026-06-13'
description: Oso Cloud is an authorization-as-a-service platform that provides a REST API for defining and enforcing relationship-based access control policies. It enables developers to model RBAC, ReBAC, and ABAC authorization patterns, manage authorization facts, and query permissions at runtime with sub-10ms latency and 99.99% availability.
examples:
- key_count: 5
  name: Delete_Facts
  slug: delete_facts
- key_count: 5
  name: Get_Policy_Metadata
  slug: get_policy_metadata
- key_count: 5
  name: Post_Actions
  slug: post_actions
- key_count: 5
  name: Post_Actions_Query
  slug: post_actions_query
- key_count: 5
  name: Post_Authorize
  slug: post_authorize
- key_count: 5
  name: Post_Authorize_Query
  slug: post_authorize_query
- key_count: 5
  name: Post_Batch
  slug: post_batch
- key_count: 5
  name: Post_Evaluate_Query
  slug: post_evaluate_query
- key_count: 5
  name: Post_Evaluate_Query_Local
  slug: post_evaluate_query_local
- key_count: 5
  name: Post_Facts
  slug: post_facts
- key_count: 5
  name: Post_List
  slug: post_list
- key_count: 5
  name: Post_List_Query
  slug: post_list_query
- key_count: 5
  name: Post_Policy
  slug: post_policy
finops:
- has_sources: false
  method: generated
  name: Oso Cloud Finops
  primary_unit: ''
  service_category: ''
  slug: oso-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oso.png
json_schemas:
- name: ActionsQuery
  property_count: 5
  slug: ActionsQuery
- name: ActionsResult
  property_count: 1
  slug: ActionsResult
- name: ApiError
  property_count: 1
  slug: ApiError
- name: ApiResult
  property_count: 1
  slug: ApiResult
- name: AuthorizeQuery
  property_count: 6
  slug: AuthorizeQuery
- name: AuthorizeResourcesQuery
  property_count: 5
  slug: AuthorizeResourcesQuery
- name: AuthorizeResourcesResult
  property_count: 1
  slug: AuthorizeResourcesResult
- name: AuthorizeResult
  property_count: 1
  slug: AuthorizeResult
- name: Bulk
  property_count: 2
  slug: Bulk
- name: ConcreteFact
  property_count: 2
  slug: ConcreteFact
- name: Constraint
  property_count: 2
  slug: Constraint
- name: Fact
  property_count: 2
  slug: Fact
- name: FactChangeset
  property_count: 0
  slug: FactChangeset
- name: GetPolicyMetadataResult
  property_count: 1
  slug: GetPolicyMetadataResult
- name: GetPolicyResult
  property_count: 1
  slug: GetPolicyResult
- name: ListQuery
  property_count: 7
  slug: ListQuery
- name: ListResult
  property_count: 2
  slug: ListResult
- name: LocalActionsQuery
  property_count: 2
  slug: LocalActionsQuery
- name: LocalActionsResult
  property_count: 1
  slug: LocalActionsResult
- name: LocalAuthQuery
  property_count: 2
  slug: LocalAuthQuery
- name: LocalAuthResult
  property_count: 1
  slug: LocalAuthResult
- name: LocalListQuery
  property_count: 3
  slug: LocalListQuery
- name: LocalListResult
  property_count: 1
  slug: LocalListResult
- name: LocalQuery
  property_count: 3
  slug: LocalQuery
- name: LocalQueryMode
  property_count: 0
  slug: LocalQueryMode
- name: LocalQueryResult
  property_count: 1
  slug: LocalQueryResult
- name: Policy
  property_count: 2
  slug: Policy
- name: PolicyError
  property_count: 2
  slug: PolicyError
- name: PolicyFailure
  property_count: 0
  slug: PolicyFailure
- name: PolicyMetadata
  property_count: 1
  slug: PolicyMetadata
- name: PolicyTestResult
  property_count: 3
  slug: PolicyTestResult
- name: Query
  property_count: 4
  slug: Query
- name: QueryDeprecated
  property_count: 2
  slug: QueryDeprecated
- name: QueryResult
  property_count: 1
  slug: QueryResult
- name: QueryResultDeprecated
  property_count: 1
  slug: QueryResultDeprecated
- name: ResourceBlockData
  property_count: 3
  slug: ResourceBlockData
- name: SavePolicyError
  property_count: 0
  slug: SavePolicyError
- name: TestSummary
  property_count: 3
  slug: TestSummary
- name: TypedId
  property_count: 2
  slug: TypedId
- name: Value
  property_count: 2
  slug: Value
jsonld:
- class_count: 0
  name: Oso Context
  property_count: 41
  slug: oso-context
layout: provider
modified: '2026-09-16'
name: Oso Cloud
nav: Providers
network: true
overview: 'Oso Cloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Centralized Authorization Data API, Check API, Local Check API, and 1 more. Tagged areas include Authorization, Access Control, RBAC, ReBAC, and ABAC.


  The Oso Cloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Oso Cloud''s developer surface includes authentication, documentation, engineering blog, pricing, changelog, and 13 more developer resources.'
plans:
- name: Oso Cloud Plans Pricing
  plan_count: 4
  slug: oso-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 3
  name: Oso Cloud Rate Limits
  slug: oso-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Oso Cloud — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: oso-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.4
  coverage:
    artifact_dirs: 22
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 61.9
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 36.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/oso/oso-2026-06-20T191220.png
security:
- kind: authentication
  name: Oso Cloud Authentication
  slug: oso-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Oso Cloud Domain Security
  slug: oso-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Oso Cloud Trust Center
  slug: oso-trust-center
  summary_line: SOC 2
slug: oso
tags:
- Authorization
- Access Control
- RBAC
- ReBAC
- ABAC
- Permissions
- Policy
- Security
- Identity
website: https://www.osohq.com
---
