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
  band: agent-ready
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
    error_semantics: derived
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: Split Agentic Access
  operation_count: 23
  slug: split-agentic-access
  summary_line: 23 operations · 9 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: http://localhost:7548
  baseurl_source: spec
  description: 'The Split Admin API is a REST API that enables programmatic management of workspaces (projects), environments, traffic types, attributes, users, groups, API keys, and change requests within the Split '
  name: Split Admin API
  phrasing_intents:
  - id: ping
    intent: Ping the Split Evaluator service
    question: Is the Split Evaluator service up and running?
  - id: getVersion
    intent: Get the Split Evaluator version
    question: Which version of the Split Evaluator service is deployed?
  - id: healthCheck
    intent: Check the Split Evaluator health
    question: Is the Split Evaluator connected to Split servers and ready to evaluate?
  phrasing_ops: 3
  slug: split-admin-api
- description: The Split JavaScript SDK provides client-side integration for feature flag evaluation in browser-based applications. It handles real-time feature flag synchronization, treatment evaluation, event trac
  name: Split JavaScript SDK
  slug: split-javascript-sdk
- description: The Split Node.js SDK enables server-side feature flag evaluation for Node.js applications with local evaluation, automatic synchronization, event tracking, and impression logging.
  name: Split Node.js SDK
  slug: split-nodejs-sdk
- description: The Split Java SDK provides server-side feature flag evaluation for Java and JVM-based applications with local treatment evaluation and streaming updates.
  name: Split Java SDK
  slug: split-java-sdk
- description: The Split Python SDK enables server-side feature flag evaluation for Python applications, suitable for Django, Flask, and other frameworks.
  name: Split Python SDK
  slug: split-python-sdk
- description: The Split React SDK provides React-specific components and hooks for integrating feature flags including a SplitProvider context, useTreatments hooks, and conditional rendering components.
  name: Split React SDK
  slug: split-react-sdk
- baseURL: http://localhost:7548
  baseurl_source: spec
  description: Endpoints for evaluating feature flags and retrieving treatment values for given keys and feature flag names.
  name: Split Evaluation API
  phrasing_intents:
  - id: getTreatment
    intent: Get one flag's treatment for a user
    question: How do I check what treatment a single feature flag returns for a user?
  - id: getTreatmentWithAttributes
    intent: Get one flag's treatment with attributes in the body
    question: How do I pass large or complex attributes when evaluating one flag?
  - id: getTreatments
    intent: Get treatments for several flags at once
    question: Can I evaluate multiple feature flags for a user in one request?
  - id: getTreatmentsWithAttributes
    intent: Evaluate several feature flags for a user
    question: How do I check which feature flag values a logged-in user gets?
  - id: getAllTreatments
    intent: Get all flag values for a user session
    question: How can I fetch every feature flag value a user has in one call?
  - id: getAllTreatmentsWithAttributes
    intent: Evaluate all flags with attributes for a user
    question: Can I pass attributes and get every flag value at once?
  phrasing_ops: 6
  slug: split-evaluation-api
- baseURL: http://localhost:7548
  baseurl_source: spec
  description: Endpoints for tracking custom events used in experimentation and metrics measurement.
  name: Split Events API
  phrasing_intents:
  - id: trackEvent
    intent: Record a custom event with query properties
    question: How do I record a custom event like a purchase or click for a user?
  - id: trackEventWithProperties
    intent: Track a custom event with properties
    question: Can I record a custom event with custom properties for a customer?
  phrasing_ops: 2
  slug: split-events-api
- baseURL: https://api.split.io/internal/api/v2
  baseurl_source: spec
  description: Manage feature flag definitions in specific environments, including targeting rules, treatments, percentage rollouts, and default treatments.
  name: Split Feature Flag Definitions API
  phrasing_intents:
  - id: getFeatureFlagDefinition
    intent: Get a feature flag's definition in an environment
    question: What treatments and targeting rules does a feature flag have in production?
  - id: createFeatureFlagDefinition
    intent: Create a feature flag definition in an environment
    question: How do I activate a feature flag in production with a baseline treatment?
  - id: updateFeatureFlagDefinition
    intent: Update a feature flag definition in an environment
    question: Can I change the default treatment of a flag in production?
  - id: deleteFeatureFlagDefinition
    intent: Delete a feature flag definition from an environment
    question: How do I deactivate a feature flag in one environment?
  - id: listFeatureFlagDefinitionsInEnvironment
    intent: List feature flag definitions in an environment
    question: Which feature flags are defined in a given environment?
  - id: killFeatureFlag
    intent: Kill a feature flag in an environment
    question: How do I turn off a feature flag in production immediately?
  - id: restoreFeatureFlag
    intent: Restore a killed feature flag in an environment
    question: How do I bring a killed feature flag back to life?
  phrasing_ops: 7
  slug: split-feature-flag-definitions-api
- baseURL: https://api.split.io/internal/api/v2
  baseurl_source: spec
  description: Create, retrieve, update, and delete feature flags (splits) within workspaces. Feature flags represent the toggles used to control feature rollouts.
  name: Split Feature Flags API
  phrasing_intents:
  - id: listFeatureFlags
    intent: List feature flags in a workspace
    question: Which feature flags exist in my Split workspace?
  - id: createFeatureFlag
    intent: Create a feature flag in a traffic type
    question: How do I create a new feature flag for a traffic type?
  - id: getFeatureFlag
    intent: Get a feature flag's metadata
    question: What traffic type and creation time does a feature flag have?
  - id: updateFeatureFlag
    intent: Update a feature flag's description or tags
    question: Can I rename a feature flag's description or tags?
  - id: deleteFeatureFlag
    intent: Delete a feature flag from a workspace
    question: How do I delete a feature flag from a workspace?
  phrasing_ops: 5
  slug: split-feature-flags-api
artifact_total: 137
asyncapis:
- description: ''
  name: Split Webhooks
  slug: split-webhooks
collections:
- collection_type: postman
  name: Split Admin API
  slug: postman-split-admin-api
- collection_type: postman
  name: Split Admin API Keys API
  slug: postman-split-api-keys-api
- collection_type: postman
  name: Split Admin Attributes API
  slug: postman-split-attributes-api
- collection_type: postman
  name: Split Admin Change Requests API
  slug: postman-split-change-requests-api
- collection_type: postman
  name: Split Admin Environments API
  slug: postman-split-environments-api
- collection_type: postman
  name: Split Admin Evaluation API
  slug: postman-split-evaluation-api
- collection_type: postman
  name: Split Admin Events API
  slug: postman-split-events-api
- collection_type: postman
  name: Split Admin Feature Flag Definitions API
  slug: postman-split-feature-flag-definitions-api
- collection_type: postman
  name: Split Admin Feature Flags API
  slug: postman-split-feature-flags-api
- collection_type: postman
  name: Split Admin Groups API
  slug: postman-split-groups-api
- collection_type: postman
  name: Split Admin Identities API
  slug: postman-split-identities-api
- collection_type: postman
  name: Split Admin Large Segments API
  slug: postman-split-large-segments-api
- collection_type: postman
  name: Split Admin Segments API
  slug: postman-split-segments-api
- collection_type: postman
  name: Split Admin Traffic Types API
  slug: postman-split-traffic-types-api
- collection_type: postman
  name: Split Admin Users API
  slug: postman-split-users-api
- collection_type: postman
  name: Split Admin Workspaces API
  slug: postman-split-workspaces-api
- collection_type: open
  name: Split Admin API
  slug: open-split-admin-api
- collection_type: open
  name: Split Admin API Keys API
  slug: open-split-api-keys-api
- collection_type: open
  name: Split Admin Attributes API
  slug: open-split-attributes-api
- collection_type: open
  name: Split Admin Change Requests API
  slug: open-split-change-requests-api
- collection_type: open
  name: Split Admin Environments API
  slug: open-split-environments-api
- collection_type: open
  name: Split Admin Evaluation API
  slug: open-split-evaluation-api
- collection_type: open
  name: Split Evaluator API
  slug: open-split-evaluator-api
- collection_type: open
  name: Split Admin Events API
  slug: open-split-events-api
- collection_type: open
  name: Split Feature Flag API
  slug: open-split-feature-flag-api
- collection_type: open
  name: Split Admin Feature Flag Definitions API
  slug: open-split-feature-flag-definitions-api
- collection_type: open
  name: Split Admin Feature Flags API
  slug: open-split-feature-flags-api
- collection_type: open
  name: Split Admin Groups API
  slug: open-split-groups-api
- collection_type: open
  name: Split Admin Identities API
  slug: open-split-identities-api
- collection_type: open
  name: Split Admin Large Segments API
  slug: open-split-large-segments-api
- collection_type: open
  name: Split Admin Segments API
  slug: open-split-segments-api
- collection_type: open
  name: Split Admin Traffic Types API
  slug: open-split-traffic-types-api
- collection_type: open
  name: Split Admin Users API
  slug: open-split-users-api
- collection_type: open
  name: Split Admin Workspaces API
  slug: open-split-workspaces-api
common:
- group: design
  href: https://artifacts.apis.io/split/rules/split-rules.yml
  title: ''
  type: Spectral
  url: rules/split-rules.yml
- group: design
  href: https://artifacts.apis.io/split/rules/split-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/split-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/split/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/split/asyncapi/split-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/split-webhooks.yml
- group: design
  href: https://artifacts.apis.io/split/data-model/split-data-model.yml
  title: ''
  type: DataModel
  url: data-model/split-data-model.yml
- group: design
  href: https://artifacts.apis.io/split/errors/split-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/split-problem-types.yml
- group: design
  href: https://artifacts.apis.io/split/conformance/split-conformance.yml
  title: ''
  type: Conformance
  url: conformance/split-conformance.yml
- group: other
  href: https://artifacts.apis.io/split/overlays/split-admin-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/split-admin-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/split/llms/split-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/split-llms.txt
- group: other
  href: https://artifacts.apis.io/split/hosts/split-hosts.yml
  title: ''
  type: Hosts
  url: hosts/split-hosts.yml
- group: build
  href: https://artifacts.apis.io/split/integrations/split-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/split-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/split/vendors/split-vendors.yml
  title: ''
  type: Vendors
  url: vendors/split-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.harness.io/hardened-images/get-started/quickstart
- group: commercial
  href: https://artifacts.apis.io/split/plans/split-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/split-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/split/rate-limits/split-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/split-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/split/finops/split-finops.yml
  title: ''
  type: FinOps
  url: finops/split-finops.yml
- group: other
  href: https://artifacts.apis.io/split/capabilities/split-capability-edges.yml
  title: Split Business Capability Map
  type: CapabilityMap
  url: capabilities/split-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/split/overview
- group: agent
  href: https://artifacts.apis.io/split/agentic-access/split-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/split-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/split/security/split-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/split-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/split/authentication/split-authentication.yml
  title: ''
  type: Authentication
  url: authentication/split-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/splitio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/split-software
- group: start
  title: ''
  type: Portal
  url: https://docs.split.io/reference/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://help.split.io/hc/en-us
- group: company
  title: ''
  type: Website
  url: https://www.split.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.harness.io/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.split.io/blog/
- group: start
  title: ''
  type: Login
  url: https://app.split.io/login
- group: docs
  href: https://artifacts.apis.io/split/json-schema/split-feature-flag-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/split-feature-flag-schema.json
- group: docs
  href: https://artifacts.apis.io/split/json-schema/split-feature-flag-definition-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/split-feature-flag-definition-schema.json
- group: docs
  href: https://artifacts.apis.io/split/json-schema/split-segment-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/split-segment-schema.json
- group: design
  href: https://artifacts.apis.io/split/json-structure/split-feature-flag-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/split-feature-flag-structure.json
- group: design
  href: https://artifacts.apis.io/split/json-structure/split-feature-flag-definition-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/split-feature-flag-definition-structure.json
- group: design
  href: https://artifacts.apis.io/split/json-ld/split-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/split-context.jsonld
- group: design
  href: https://artifacts.apis.io/split/rules/split-rules.yml
  title: ''
  type: SpectralRules
  url: rules/split-rules.yml
- group: design
  href: https://artifacts.apis.io/split/vocabulary/split-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/split-vocabulary.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.split.io/llms.txt
created: '2026-03-20'
description: Split, now part of Harness Feature Management and Experimentation, is a feature flag and experimentation platform that enables teams to safely release features with controlled rollouts and measure their impact. Their developer platform provides REST APIs for managing feature flags, environments, segments, and workspaces, along with SDKs for evaluating feature flags across multiple languages and platforms.
examples:
- key_count: 2
  name: Split Get Treatment Example
  slug: split-get-treatment-example
- key_count: 2
  name: Split List Feature Flags Example
  slug: split-list-feature-flags-example
- key_count: 2
  name: Split List Workspaces Example
  slug: split-list-workspaces-example
features:
- Individual free for solo devs, up to 10 MAU
- 'Team: per-MAU pricing (custom)'
- 'Enterprise: Statistical Engine, Causal Impact, SCIM/SSO'
- Now Harness Feature Management & Experimentation (FME)
- Server-side and client-side SDKs
- Targeting rules with attributes
- Experimentation with frequentist and Bayesian inference
- 'Admin API: 80 req/min/org'
- Datafile-based SDK distribution (CDN-backed)
- 'Events API: 100 events per request'
- OAuth 2.0 + API keys
- Webhooks for split changes and rollouts
- Audit logs (Enterprise)
- Streaming changes (server-sent events)
- Causal Impact analysis for treatment effect
- Integration with Datadog, NewRelic, Segment for guardrails
finops:
- has_sources: true
  method: generated
  name: Split Finops
  primary_unit: ''
  service_category: Feature Management
  slug: split-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/split.png
json_schemas:
- name: AllTreatmentsResult
  property_count: 0
  slug: split-all-treatments-result
- name: AllTreatmentsResult
  property_count: 0
  slug: split-alltreatmentsresult
- name: ApiKey
  property_count: 6
  slug: split-apikey
- name: ApiKeyCreate
  property_count: 5
  slug: split-apikeycreate
- name: Attribute
  property_count: 6
  slug: split-attribute
- name: Bucket
  property_count: 2
  slug: split-bucket
- name: ChangeRequest
  property_count: 9
  slug: split-changerequest
- name: ChangeRequestList
  property_count: 4
  slug: split-changerequestlist
- name: Condition
  property_count: 2
  slug: split-condition
- name: Environment
  property_count: 3
  slug: split-environment
- name: EnvironmentCreate
  property_count: 2
  slug: split-environmentcreate
- name: EnvironmentRef
  property_count: 2
  slug: split-environmentref
- name: EnvironmentUpdate
  property_count: 2
  slug: split-environmentupdate
- name: EvaluationAttributes
  property_count: 2
  slug: split-evaluation-attributes
- name: EvaluationAttributes
  property_count: 2
  slug: split-evaluationattributes
- name: EventProperties
  property_count: 1
  slug: split-event-properties
- name: EventProperties
  property_count: 1
  slug: split-eventproperties
- name: FeatureFlagCreate
  property_count: 3
  slug: split-feature-flag-create
- name: FeatureFlagDefinitionCreate
  property_count: 6
  slug: split-feature-flag-definition-create
- name: FeatureFlagDefinitionList
  property_count: 4
  slug: split-feature-flag-definition-list
- name: Split Feature Flag Definition
  property_count: 12
  slug: split-feature-flag-definition
- name: FeatureFlagDefinitionUpdate
  property_count: 7
  slug: split-feature-flag-definition-update
- name: FeatureFlagList
  property_count: 4
  slug: split-feature-flag-list
- name: Split Feature Flag
  property_count: 5
  slug: split-feature-flag
- name: FeatureFlagUpdate
  property_count: 2
  slug: split-feature-flag-update
- name: FeatureFlag
  property_count: 5
  slug: split-featureflag
- name: FeatureFlagCreate
  property_count: 3
  slug: split-featureflagcreate
- name: FeatureFlagDefinition
  property_count: 12
  slug: split-featureflagdefinition
- name: FeatureFlagDefinitionCreate
  property_count: 6
  slug: split-featureflagdefinitioncreate
- name: FeatureFlagDefinitionList
  property_count: 4
  slug: split-featureflagdefinitionlist
- name: FeatureFlagDefinitionUpdate
  property_count: 7
  slug: split-featureflagdefinitionupdate
- name: FeatureFlagList
  property_count: 4
  slug: split-featureflaglist
- name: FeatureFlagUpdate
  property_count: 2
  slug: split-featureflagupdate
- name: Group
  property_count: 4
  slug: split-group
- name: GroupCreate
  property_count: 2
  slug: split-groupcreate
- name: GroupRef
  property_count: 2
  slug: split-groupref
- name: HealthCheckResponse
  property_count: 2
  slug: split-health-check-response
- name: HealthCheckResponse
  property_count: 2
  slug: split-healthcheckresponse
- name: LargeSegmentList
  property_count: 4
  slug: split-largesegmentlist
- name: Matcher
  property_count: 8
  slug: split-matcher
- name: Split Segment
  property_count: 6
  slug: split-segment
- name: SegmentKeysList
  property_count: 4
  slug: split-segmentkeyslist
- name: SegmentKeysUpdate
  property_count: 2
  slug: split-segmentkeysupdate
- name: SegmentList
  property_count: 4
  slug: split-segmentlist
- name: Tag
  property_count: 1
  slug: split-tag
- name: TargetingRule
  property_count: 2
  slug: split-targetingrule
- name: TrafficType
  property_count: 2
  slug: split-traffictype
- name: TreatmentResult
  property_count: 3
  slug: split-treatment-result
- name: Treatment
  property_count: 3
  slug: split-treatment
- name: TreatmentResult
  property_count: 3
  slug: split-treatmentresult
- name: TreatmentsResult
  property_count: 0
  slug: split-treatments-result
- name: TreatmentsResult
  property_count: 0
  slug: split-treatmentsresult
- name: User
  property_count: 6
  slug: split-user
- name: UserInvite
  property_count: 2
  slug: split-userinvite
- name: UserList
  property_count: 4
  slug: split-userlist
- name: UserUpdate
  property_count: 3
  slug: split-userupdate
- name: Workspace
  property_count: 3
  slug: split-workspace
- name: WorkspaceList
  property_count: 4
  slug: split-workspacelist
json_structures:
- name: Split Feature Flag Definition Structure
  property_count: 0
  slug: split-feature-flag-definition-structure
- name: Split Feature Flag Structure
  property_count: 0
  slug: split-feature-flag-structure
- name: Split Structure
  property_count: 0
  slug: split-structure
jsonld:
- class_count: 0
  name: Split Context
  property_count: 11
  slug: split-context
layout: provider
modified: '2026-05-19'
name: Split
nav: Providers
network: true
overview: 'Split publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Admin API, Evaluation API, Events API, and 7 more. Tagged areas include Experimentation, Feature Flags, Feature Management, Rollouts, and SDK.


  The Split catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Split''s developer surface includes getting-started guide, authentication, developer portal, documentation, engineering blog, and 33 more developer resources.'
plans:
- name: Split Plans Pricing
  plan_count: 3
  slug: split-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 3
  name: Split Rate Limits
  slug: split-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Split — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: split-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Split API Rules
  rule_count: 11
  severity_counts:
    error: 4
    hint: 0
    info: 2
    warn: 5
  slug: split-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.64
      facet: regulatory
      mean: 15.1
      score: 19.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.38
  coverage:
    artifact_dirs: 36
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 31.8
    contract_quality: 68.8
    developer_ergonomics: 47.1
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/split/split-2026-06-20T194330.png
security:
- kind: authentication
  name: Split Authentication
  slug: split-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Split Domain Security
  slug: split-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: split-create-feature-flag
  slug: split-create-feature-flag
  url: https://artifacts.apis.io/split/skills/split-create-feature-flag.md
- name: split-evaluate-feature-flag
  slug: split-evaluate-feature-flag
  url: https://artifacts.apis.io/split/skills/split-evaluate-feature-flag.md
- name: split-track-event
  slug: split-track-event
  url: https://artifacts.apis.io/split/skills/split-track-event.md
slug: split
tags:
- Experimentation
- Feature Flags
- Feature Management
- Rollouts
- SDK
website: https://www.split.io/
---
