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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: StepZen Agentic Access
  operation_count: 8
  slug: stepzen-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- description: 'GraphQL API platform for connecting to REST, databases, and other backends, automatically generating a GraphQL schema and resolvers from your data sources. Supports authentication via API key, OAuth, '
  name: StepZen GraphQL API
  slug: stepzen-api
- description: REST API for managing StepZen accounts, deployed GraphQL endpoints, API keys, and usage metrics programmatically.
  name: StepZen Admin API
  slug: stepzen-admin-api
- baseURL: https://{account}.stepzen.net/{folder}/{name}/__graphql
  baseurl_source: declared
  description: Account information and settings
  name: StepZen Account API
  slug: stepzen-account-api
- baseURL: https://{account}.stepzen.net/{folder}/{name}/__graphql
  baseurl_source: declared
  description: Manage API keys for endpoint access
  name: StepZen API Keys API
  slug: stepzen-api-keys-api
- baseURL: https://{account}.stepzen.net/{folder}/{name}/__graphql
  baseurl_source: declared
  description: Manage deployed GraphQL API endpoints
  name: StepZen Endpoints API
  slug: stepzen-endpoints-api
artifact_total: 29
collections:
- collection_type: open
  name: StepZen Admin Account API
  slug: open-stepzen-account-api
- collection_type: open
  name: StepZen Admin API
  slug: open-stepzen-admin
- collection_type: open
  name: StepZen Admin Account API Keys API
  slug: open-stepzen-api-keys-api
- collection_type: open
  name: StepZen Admin Account Endpoints API
  slug: open-stepzen-endpoints-api
common:
- group: other
  href: https://artifacts.apis.io/stepzen/vendors/stepzen-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stepzen-vendors.yml
- group: design
  href: https://artifacts.apis.io/stepzen/rules/stepzen-rules.yml
  title: ''
  type: Spectral
  url: rules/stepzen-rules.yml
- group: design
  href: https://artifacts.apis.io/stepzen/rules/stepzen-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/stepzen-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/stepzen/json-ld/stepzen-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stepzen-context.jsonld
- group: design
  href: https://artifacts.apis.io/stepzen/vocabulary/stepzen-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stepzen-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stepzen/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stepzen/data-model/stepzen-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stepzen-data-model.yml
- group: design
  href: https://artifacts.apis.io/stepzen/errors/stepzen-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stepzen-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stepzen/conformance/stepzen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stepzen-conformance.yml
- group: other
  href: https://artifacts.apis.io/stepzen/hosts/stepzen-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stepzen-hosts.yml
- group: build
  href: https://artifacts.apis.io/stepzen/integrations/stepzen-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stepzen-integration-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ibm.com/search?q=getting%20started
- group: commercial
  href: https://artifacts.apis.io/stepzen/plans/stepzen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stepzen-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stepzen/rate-limits/stepzen-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stepzen-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stepzen/finops/stepzen-finops.yml
  title: ''
  type: FinOps
  url: finops/stepzen-finops.yml
- group: other
  href: https://artifacts.apis.io/stepzen/capabilities/stepzen-capability-edges.yml
  title: StepZen Business Capability Map
  type: X-CapabilityMap
  url: capabilities/stepzen-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stepzen/agentic-access/stepzen-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stepzen-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stepzen/security/stepzen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stepzen-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stepzen/authentication/stepzen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stepzen-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stepzen
- group: start
  title: ''
  type: Portal
  url: https://stepzen.com/
- group: docs
  title: ''
  type: Documentation
  url: https://stepzen.com/docs
- group: company
  title: ''
  type: Website
  url: https://stepzen.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stepzen-dev
- group: other
  title: ''
  type: Dashboard
  url: https://dashboard.ibm.stepzen.com/
- group: other
  title: ''
  type: IBM Product Page
  url: https://www.ibm.com/products/api-connect
created: '2026-03-16'
description: StepZen (now IBM API Connect Essentials) is a GraphQL-as-a-Service platform that enables developers to build, deploy, and manage GraphQL APIs by connecting to multiple backends including REST APIs, SQL databases, NoSQL databases, GraphQL endpoints, and SOAP services. APIs are defined declaratively using GraphQL SDL with custom directives like @rest and @dbquery. StepZen runs a high-performance in-memory Golang GraphQL engine deployed on Kubernetes, optimizing queries at runtime for low latency and high throughput.
examples:
- key_count: 4
  name: StepZen List Endpoints Example
  slug: stepzen-list-endpoints-example
finops:
- has_sources: false
  method: generated
  name: StepZen Finops
  primary_unit: request
  service_category: API
  slug: stepzen-finops
  template: true
graphqls:
- description: 'GraphQL API platform for connecting to REST, databases, and other backends, automatically generating a GraphQL schema and resolvers from your data sources. Supports authentication via API key, OAuth, '
  name: StepZen GraphQL API
  slug: stepzen-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stepzen.png
json_schemas:
- name: Account
  property_count: 6
  slug: stepzen-account
- name: ApiKey
  property_count: 5
  slug: stepzen-api-key
- name: ApiKeysListResponse
  property_count: 1
  slug: stepzen-api-keys-list-response
- name: CreateApiKeyRequest
  property_count: 2
  slug: stepzen-create-api-key-request
- name: CreateEndpointRequest
  property_count: 3
  slug: stepzen-create-endpoint-request
- name: StepZen Endpoint
  property_count: 7
  slug: stepzen-endpoint
- name: EndpointsListResponse
  property_count: 2
  slug: stepzen-endpoints-list-response
json_structures:
- name: StepZen Endpoint Structure
  property_count: 0
  slug: stepzen-endpoint-structure
jsonld:
- class_count: 14
  name: Stepzen Context
  property_count: 3
  slug: stepzen-context
layout: provider
modified: '2026-05-19'
name: StepZen
nav: Providers
network: true
overview: 'StepZen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, API Keys API, Endpoints API, and 2 more. Tagged areas include Backend Integration, GraphQL, API Gateway, REST to GraphQL, and IBM.


  The StepZen catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  StepZen''s developer surface includes getting-started guide, authentication, developer portal, documentation, and 22 more developer resources.'
plans:
- name: StepZen Plans Pricing
  plan_count: 3
  slug: stepzen-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: StepZen Rate Limits
  slug: stepzen-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: StepZen — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: stepzen-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: StepZen API Rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 4
  slug: stepzen-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.69
  coverage:
    artifact_dirs: 31
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 67.3
    developer_ergonomics: 33.1
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 34.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: StepZen Authentication
  slug: stepzen-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: StepZen Domain Security
  slug: stepzen-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: stepzen-create-list-delete-api-key
  slug: stepzen-create-list-delete-api-key
  url: https://artifacts.apis.io/stepzen/skills/stepzen-create-list-delete-api-key.md
slug: stepzen
tags:
- Backend Integration
- GraphQL
- API Gateway
- REST to GraphQL
- IBM
- Data Federation
website: https://stepzen.com/
---
