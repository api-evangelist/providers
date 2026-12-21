---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 38
  human_in_the_loop: 1
  name: TIBCO Agentic Access
  operation_count: 85
  slug: tibco-agentic-access
  summary_line: 85 operations · 38 acting · 1 human-in-the-loop
api_count: 4
apis:
- baseURL: https://messaging.cloud.tibco.com/api/v1
  baseurl_source: declared
  description: Enterprise messaging API supporting EMS (Enterprise Message Service) and FTL (Fast Transport Layer).
  name: TIBCO Messaging API
  slug: tibco-messaging-api
- baseURL: https://api.tibco.com/businessevents/v1
  baseurl_source: contract
  description: Manage inference agents
  name: TIBCO Agents API
  slug: tibco-agents-api
- baseURL: https://spotfire.cloud.tibco.com/api/rest/v1
  baseurl_source: contract
  description: Manage Spotfire analysis files
  name: TIBCO Analyses API
  slug: tibco-analyses-api
- baseURL: https://api.mashery.com/v3
  baseurl_source: contract
  description: Manage developer applications
  name: TIBCO Applications API
  slug: tibco-applications-api
- baseURL: https://integration.cloud.tibco.com/api/v1
  baseurl_source: declared
  description: Manage integration applications
  name: TIBCO Apps API
  slug: tibco-apps-api
- baseURL: https://api.tibco.com/businessevents/v1
  baseurl_source: contract
  description: Manage event channels and destinations
  name: TIBCO Channels API
  slug: tibco-channels-api
- baseURL: https://integration.cloud.tibco.com/api/v1
  baseurl_source: declared
  description: Manage connector connections
  name: TIBCO Connections API
  slug: tibco-connections-api
- baseURL: https://spotfire.cloud.tibco.com/api/rest/v1
  baseurl_source: contract
  description: Manage data source connections
  name: TIBCO Data Sources API
  slug: tibco-data-sources-api
- baseURL: https://api.tibco.com/businessevents/v1
  baseurl_source: contract
  description: Manage decision tables for rule evaluation
  name: TIBCO Decision Tables API
  slug: tibco-decision-tables-api
- baseURL: https://integration.cloud.tibco.com/api/v1
  baseurl_source: declared
  description: Deploy and manage running app instances
  name: TIBCO Deployments API
  slug: tibco-deployments-api
- baseURL: https://api.mashery.com/v3
  baseurl_source: contract
  description: Manage API endpoints within services
  name: TIBCO Endpoints API
  slug: tibco-endpoints-api
- baseURL: https://integration.cloud.tibco.com/api/v1
  baseurl_source: declared
  description: Manage deployment environments
  name: TIBCO Environments API
  slug: tibco-environments-api
- baseURL: https://api.tibco.com/businessevents/v1
  baseurl_source: contract
  description: Submit and query complex events
  name: TIBCO Events API
  slug: tibco-events-api
- baseURL: https://integration.cloud.tibco.com/api/v1
  baseurl_source: declared
  description: Manage Flogo flows and activities
  name: TIBCO Flows API
  slug: tibco-flows-api
- baseURL: https://spotfire.cloud.tibco.com/api/rest/v1
  baseurl_source: contract
  description: Manage user groups
  name: TIBCO Groups API
  slug: tibco-groups-api
- baseURL: https://spotfire.cloud.tibco.com/api/rest/v1
  baseurl_source: contract
  description: Manage Spotfire library items and folders
  name: TIBCO Library API
  slug: tibco-library-api
- baseURL: https://api.mashery.com/v3
  baseurl_source: contract
  description: Manage developer portal members
  name: TIBCO Members API
  slug: tibco-members-api
- baseURL: https://spotfire.cloud.tibco.com/api/rest/v1
  baseurl_source: contract
  description: Manage Spotfire Server nodes and services
  name: TIBCO Nodes API
  slug: tibco-nodes-api
- baseURL: https://api.mashery.com/v3
  baseurl_source: contract
  description: Manage API packages for bundling services
  name: TIBCO Packages API
  slug: tibco-packages-api
- baseURL: https://api.mashery.com/v3
  baseurl_source: contract
  description: Manage subscription plans within packages
  name: TIBCO Plans API
  slug: tibco-plans-api
- baseURL: https://api.mashery.com/v3
  baseurl_source: contract
  description: API usage reporting and analytics
  name: TIBCO Reports API
  slug: tibco-reports-api
- baseURL: https://api.mashery.com/v3
  baseurl_source: contract
  description: The Rest API from TIBCO — 2 operation(s) for rest.
  name: TIBCO Rest API
  slug: tibco-rest-api
- baseURL: https://api.tibco.com/businessevents/v1
  baseurl_source: contract
  description: Manage business rules and rule sets
  name: TIBCO Rules API
  slug: tibco-rules-api
- baseURL: https://spotfire.cloud.tibco.com/api/rest/v1
  baseurl_source: contract
  description: Manage scheduled analysis updates
  name: TIBCO Scheduled Updates API
  slug: tibco-scheduled-updates-api
- baseURL: https://api.tibco.com/businessevents/v1
  baseurl_source: contract
  description: Manage metric scorecards and dashboards
  name: TIBCO Scorecards API
  slug: tibco-scorecards-api
- baseURL: https://spotfire.cloud.tibco.com/api/rest/v1
  baseurl_source: contract
  description: Manage Spotfire users
  name: TIBCO Users API
  slug: tibco-users-api
artifact_total: 73
asyncapis:
- description: Enterprise messaging API supporting TIBCO Enterprise Message Service (EMS) and FTL (TIBCO FTL) for reliable, high-performance messaging. Supports JMS-compatible publish-subscribe and point-to-point me
  name: TIBCO Messaging API
  slug: tibco-messaging-asyncapi
collections:
- collection_type: open
  name: TIBCO BusinessEvents Agents API
  slug: open-tibco-agents-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Analyses API
  slug: open-tibco-analyses-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Applications API
  slug: open-tibco-applications-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Apps API
  slug: open-tibco-apps-api
- collection_type: open
  name: TIBCO BusinessEvents API
  slug: open-tibco-businessevents
- collection_type: open
  name: TIBCO BusinessEvents Agents Channels API
  slug: open-tibco-channels-api
- collection_type: open
  name: TIBCO Cloud Integration API
  slug: open-tibco-cloud-integration
- collection_type: open
  name: TIBCO BusinessEvents Agents Connections API
  slug: open-tibco-connections-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Data Sources API
  slug: open-tibco-data-sources-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Decision Tables API
  slug: open-tibco-decision-tables-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Deployments API
  slug: open-tibco-deployments-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Endpoints API
  slug: open-tibco-endpoints-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Environments API
  slug: open-tibco-environments-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Events API
  slug: open-tibco-events-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Flows API
  slug: open-tibco-flows-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Groups API
  slug: open-tibco-groups-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Library API
  slug: open-tibco-library-api
- collection_type: open
  name: TIBCO Mashery API Management
  slug: open-tibco-mashery
- collection_type: open
  name: TIBCO BusinessEvents Agents Members API
  slug: open-tibco-members-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Nodes API
  slug: open-tibco-nodes-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Packages API
  slug: open-tibco-packages-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Plans API
  slug: open-tibco-plans-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Reports API
  slug: open-tibco-reports-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Rest API
  slug: open-tibco-rest-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Rules API
  slug: open-tibco-rules-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Scheduled Updates API
  slug: open-tibco-scheduled-updates-api
- collection_type: open
  name: TIBCO BusinessEvents Agents Scorecards API
  slug: open-tibco-scorecards-api
- collection_type: open
  name: TIBCO Spotfire Analytics API
  slug: open-tibco-spotfire
- collection_type: open
  name: TIBCO BusinessEvents Agents Users API
  slug: open-tibco-users-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tibco/overview
- group: commercial
  href: https://artifacts.apis.io/tibco/plans/tibco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tibco-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tibco/rate-limits/tibco-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tibco-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tibco/finops/tibco-finops.yml
  title: ''
  type: FinOps
  url: finops/tibco-finops.yml
- group: company
  title: ''
  type: Website
  url: https://tibco.com
- group: other
  href: https://artifacts.apis.io/tibco/capabilities/tibco-capability-edges.yml
  title: TIBCO Business Capability Map
  type: CapabilityMap
  url: capabilities/tibco-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tibco/agentic-access/tibco-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tibco-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tibco/security/tibco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tibco-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tibco/authentication/tibco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tibco-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tibco/scopes/tibco-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tibco-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.tibco.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tibco.com
- group: operate
  title: ''
  type: Support
  url: https://support.tibco.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tibco.com
- group: company
  title: ''
  type: Blog
  url: https://www.tibco.com/blog
- group: build
  title: ''
  type: GitHub
  url: https://github.com/tibco
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tibco
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/tibco
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tibco.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tibco.com/legal/privacy
- group: design
  href: https://artifacts.apis.io/tibco/json-ld/tibco-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tibco-context.jsonld
- group: docs
  href: https://artifacts.apis.io/tibco/json-schema/tibco-integration-app-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tibco-integration-app-schema.json
- group: docs
  href: https://artifacts.apis.io/tibco/json-schema/tibco-api-service-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tibco-api-service-schema.json
- group: design
  href: https://artifacts.apis.io/tibco/rules/tibco-rules.yml
  title: ''
  type: Spectral
  url: rules/tibco-rules.yml
- group: design
  href: https://artifacts.apis.io/tibco/vocabulary/tibco-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tibco-vocabulary.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.tibco.com/llms.txt
created: '2024'
description: APIs and services provided by TIBCO Software Inc., a global leader in integration, API management, and analytics software.
examples:
- key_count: 2
  name: TIBCO Cloud Integration List Apps Example
  slug: tibco-cloud-integration-list-apps-example
- key_count: 2
  name: TIBCO Mashery List Api Services Example
  slug: tibco-mashery-list-api-services-example
- key_count: 2
  name: TIBCO Spotfire List Library Items Example
  slug: tibco-spotfire-list-library-items-example
finops:
- has_sources: true
  method: generated
  name: TIBCO Finops
  primary_unit: ''
  service_category: Integration & Analytics
  slug: tibco-finops
  template: false
image: https://www.tibco.com/sites/tibco/files/media_entity/2021-04/TIBCO-logo.svg
json_schemas:
- name: TIBCO Mashery API Service
  property_count: 10
  slug: tibco-api-service
- name: TIBCO Cloud Integration App
  property_count: 11
  slug: tibco-integration-app
json_structures:
- name: TIBCO Integration App Structure
  property_count: 0
  slug: tibco-integration-app-structure
jsonld:
- class_count: 0
  name: Tibco Context
  property_count: 13
  slug: tibco-context
layout: provider
modified: '2026-09-16'
name: TIBCO
nav: Providers
network: true
overview: 'TIBCO publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Messaging API, Agents API, Analyses API, and 23 more. Tagged areas include Analytics, API Management, Cloud, Enterprise Software, and Integration.


  The TIBCO catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  TIBCO''s developer surface includes authentication, developer portal, documentation, support, engineering blog, GitHub presence, and 20 more developer resources.'
plans:
- name: TIBCO Plans Pricing
  plan_count: 1
  slug: tibco-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: TIBCO Rate Limits
  slug: tibco-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: TIBCO — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 7
  slug: tibco-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TIBCO — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tibco-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: TIBCO API Rules
  rule_count: 13
  severity_counts:
    error: 4
    hint: 0
    info: 4
    warn: 5
  slug: tibco-rules
scopes:
- name: TIBCO Scopes
  scope_count: 0
  slug: tibco-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 41.4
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
    base: 39.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.4
  coverage:
    artifact_dirs: 26
    catalog_earned: 56.0
    catalog_earned_first_party: 0.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 21.3
    contract_governance: 27.3
    contract_quality: 66.6
    developer_ergonomics: 32.6
    discoverability: 69.6
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 48.0
      derived: 0
      marker_coverage: 0.0
      total: 25
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tibco/tibco-2026-08-17T082218.png
security:
- kind: authentication
  name: TIBCO Authentication
  slug: tibco-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: TIBCO Domain Security
  slug: tibco-domain-security
  summary_line: TLSv1.2 · DMARC
slug: tibco
tags:
- Analytics
- API Management
- Cloud
- Enterprise Software
- Integration
- Messaging
- Real-Time Data
- Real-Time
website: https://tibco.com
---
