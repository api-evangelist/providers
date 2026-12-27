---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 0
  name: Google Cloud Pub/Sub Agentic Access
  operation_count: 74
  slug: google-cloud-pubsub-agentic-access
  summary_line: 74 operations · 45 acting
api_count: 4
apis:
- baseURL: https://pubsublite.googleapis.com
  baseurl_source: declared
  description: The Admin API from Google Cloud Pub/Sub — 13 operation(s) for admin.
  name: Google Cloud Pub/Sub Admin API
  phrasing_intents:
  - id: pubsublite.admin.projects.locations.operations.delete
    intent: Delete a Pub/Sub Lite admin operation
    question: Can I clear an old admin operation record from a location?
  - id: pubsublite.admin.projects.locations.operations.get
    intent: Get a Pub/Sub Lite admin operation
    question: How do I check the status of a long-running Pub/Sub Lite admin operation?
  - id: pubsublite.admin.projects.locations.operations.list
    intent: List admin operations in a location
    question: Which long-running admin operations are in progress in a location?
  - id: pubsublite.admin.projects.locations.operations.cancel
    intent: Cancel a Pub/Sub Lite admin operation
    question: Can I cancel a long-running admin operation that is still running?
  - id: pubsublite.admin.projects.locations.subscriptions.create
    intent: Create a subscription in a location
    question: How do I create a subscription to a topic in a location?
  - id: pubsublite.admin.projects.locations.subscriptions.list
    intent: List subscriptions in a location
    question: Which subscriptions exist in a Pub/Sub Lite location?
  - id: pubsublite.admin.projects.locations.subscriptions.delete
    intent: Delete a subscription in a location
    question: How do I delete a subscription from a location?
  - id: pubsublite.admin.projects.locations.subscriptions.get
    intent: Get a subscription in a location
    question: What topic and delivery config does a subscription use in a location?
  phrasing_ops: 23
  slug: google-cloud-pubsub-admin-api
- baseURL: https://pubsublite.googleapis.com
  baseurl_source: declared
  description: The Cursor API from Google Cloud Pub/Sub — 2 operation(s) for cursor.
  name: Google Cloud Pub/Sub Cursor API
  phrasing_intents:
  - id: pubsublite.cursor.projects.locations.subscriptions.commitCursor
    intent: Commit a subscription cursor
    question: How do I commit a cursor so a subscription picks up where it left off?
  - id: pubsublite.cursor.projects.locations.subscriptions.cursors.list
    intent: List committed cursors for a subscription
    question: What cursor positions have been committed for my subscription?
  phrasing_ops: 2
  slug: google-cloud-pubsub-cursor-api
- baseURL: https://pubsub.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Pub/Sub — 35 operation(s) for projects.
  name: Google Cloud Pub/Sub Projects API
  phrasing_intents:
  - id: pubsub.projects.snapshots.create
    intent: Create a snapshot of a subscription
    question: How do I take a snapshot of a subscription's backlog at a point in time?
  - id: pubsub.projects.snapshots.delete
    intent: Delete a snapshot
    question: How do I delete a snapshot I no longer need?
  - id: pubsub.projects.snapshots.patch
    intent: Update a snapshot
    question: Can I change the labels on an existing snapshot?
  - id: pubsub.projects.snapshots.get
    intent: Get a snapshot
    question: What topic and subscription backlog does a snapshot capture?
  - id: pubsub.projects.snapshots.testIamPermissions
    intent: Check IAM permissions on a snapshot
    question: Which IAM permissions does my account have on a snapshot?
  - id: pubsub.projects.snapshots.getIamPolicy
    intent: Get the IAM policy of a snapshot
    question: What access control policy is set on a snapshot?
  - id: pubsub.projects.snapshots.list
    intent: List snapshots in a project
    question: Which snapshots exist in my project?
  - id: pubsub.projects.snapshots.setIamPolicy
    intent: Set the IAM policy of a snapshot
    question: How do I replace the access policy on a snapshot?
  phrasing_ops: 46
  slug: google-cloud-pubsub-projects-api
- baseURL: https://pubsublite.googleapis.com
  baseurl_source: declared
  description: The TopicStats API from Google Cloud Pub/Sub — 3 operation(s) for topicstats.
  name: Google Cloud Pub/Sub Topic Stats API
  phrasing_intents:
  - id: pubsublite.topicStats.projects.locations.topics.computeHeadCursor
    intent: Get the head cursor of a topic partition
    question: What is the latest offset in a Pub/Sub Lite topic partition?
  - id: pubsublite.topicStats.projects.locations.topics.computeTimeCursor
    intent: Find the cursor for a publish or event time
    question: How do I seek a Pub/Sub Lite topic partition to a specific publish time?
  - id: pubsublite.topicStats.projects.locations.topics.computeMessageStats
    intent: Compute message stats for a partition range
    question: What is the message count and byte size for a range of messages in a partition?
  phrasing_ops: 3
  slug: google-cloud-pubsub-topicstats-api
artifact_total: 45
asyncapis:
- description: Google Cloud Pub/Sub is a fully managed, real-time messaging service for sending and receiving messages between independent applications. This AsyncAPI document describes Pub/Sub's event-driven surfac
  name: Google Cloud Pub/Sub Messaging Surface
  slug: google-cloud-pubsub-asyncapi
collections:
- collection_type: open
  name: Google Cloud Pub/Sub Schemas API
  slug: open-google-cloud-pubsub-schemas-api
- collection_type: open
  name: Google Cloud Pub/Sub Schemas Subscriptions API
  slug: open-google-cloud-pubsub-subscriptions-api
- collection_type: open
  name: Google Cloud Pub/Sub Schemas Topics API
  slug: open-google-cloud-pubsub-topics-api
- collection_type: open
  name: Google Cloud Pub/Sub API
  slug: open-google-cloud-pubsub
common:
- group: auth
  title: ''
  type: Compliance
  url: https://cloud.google.com/compliance
- group: auth
  href: https://artifacts.apis.io/google-cloud-pubsub/security/google-cloud-pubsub-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/google-cloud-pubsub-trust-center.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-pubsub/overlays/google-cloud-pubsub-admin-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-cloud-pubsub-admin-api-phrasing-overlay.yaml
- group: auth
  title: ''
  type: TrustCenter
  url: https://cloud.google.com/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.google.com/accounts/TOS
- group: operate
  title: ''
  type: Support
  url: https://support.google.com/
- group: other
  title: ''
  type: Leadership
  url: https://cloud.google.com/products/management
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog
- group: other
  href: https://artifacts.apis.io/google-cloud-pubsub/capabilities/google-cloud-pubsub-capability-edges.yml
  title: Google Cloud Pub/Sub Business Capability Map
  type: X-CapabilityMap
  url: capabilities/google-cloud-pubsub-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-pubsub/integrations/google-cloud-pubsub-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/google-cloud-pubsub-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-pubsub/rules/google-cloud-pubsub-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-pubsub-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-pubsub/rules/google-cloud-pubsub-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-pubsub-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-pubsub/rules/google-cloud-pubsub-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-pubsub-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-pubsub/vocabulary/google-cloud-pubsub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-pubsub-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-pubsub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-pubsub/data-model/google-cloud-pubsub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-pubsub-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-pubsub/cli/google-cloud-pubsub-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-pubsub-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-pubsub/changelog/google-cloud-pubsub-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-pubsub-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-pubsub/conventions/google-cloud-pubsub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-pubsub-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: design
  href: https://artifacts.apis.io/google-cloud-pubsub/lifecycle/google-cloud-pubsub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-pubsub-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-pubsub/errors/google-cloud-pubsub-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-pubsub-error-codes.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-pubsub/errors/google-cloud-pubsub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-pubsub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-pubsub/conformance/google-cloud-pubsub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-pubsub-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-pubsub/llms/google-cloud-pubsub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-pubsub-llms.txt
- group: build
  href: https://artifacts.apis.io/google-cloud-pubsub/mcp/google-cloud-pubsub-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/google-cloud-pubsub-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-pubsub/mcp/google-cloud-pubsub-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-cloud-pubsub-mcp.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-pubsub/well-known/google-cloud-pubsub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-pubsub-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-pubsub/hosts/google-cloud-pubsub-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/google-cloud-pubsub-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-pubsub/packages/google-cloud-pubsub-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-pubsub-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-pubsub/packages/google-cloud-pubsub-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-pubsub-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy?hl=en&fg=1
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S556671407:1794453684119184
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/pubsub/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.google.com/pubsub/docs/reference/rest
- group: operate
  title: ''
  type: ChangeLog
  url: https://cloud.google.com/pubsub/docs/release-notes
- group: commercial
  href: https://artifacts.apis.io/google-cloud-pubsub/plans/google-cloud-pubsub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-pubsub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-pubsub/rate-limits/google-cloud-pubsub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-pubsub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-pubsub/finops/google-cloud-pubsub-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-pubsub-finops.yml
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/pubsub
- group: agent
  href: https://artifacts.apis.io/google-cloud-pubsub/agentic-access/google-cloud-pubsub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-pubsub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-pubsub/security/google-cloud-pubsub-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-pubsub-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-pubsub/security/google-cloud-pubsub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-pubsub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-pubsub/authentication/google-cloud-pubsub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-pubsub-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-pubsub/scopes/google-cloud-pubsub-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-pubsub-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/pubsub/docs/quickstarts
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/pubsub/pricing
- group: design
  href: https://artifacts.apis.io/google-cloud-pubsub/json-ld/google-cloud-pubsub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-pubsub-context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
created: '2026-03-13'
description: Google Cloud Pub/Sub is a fully managed, real-time messaging service that allows you to send and receive messages between independent applications. It provides reliable, many-to-many, asynchronous messaging that decouples senders and receivers.
finops:
- has_sources: false
  method: generated
  name: Google Cloud Pub/Sub Finops
  primary_unit: request
  service_category: API
  slug: google-cloud-pubsub-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-pubsub.png
json_schemas:
- name: CommitCursorRequest
  property_count: 2
  slug: google-cloud-pubsub-commit-cursor-request
- name: CommitCursorResponse
  property_count: 0
  slug: google-cloud-pubsub-commit-cursor-response
- name: ComputeHeadCursorRequest
  property_count: 1
  slug: google-cloud-pubsub-compute-head-cursor-request
- name: ComputeHeadCursorResponse
  property_count: 1
  slug: google-cloud-pubsub-compute-head-cursor-response
- name: ComputeMessageStatsRequest
  property_count: 3
  slug: google-cloud-pubsub-compute-message-stats-request
- name: ComputeMessageStatsResponse
  property_count: 4
  slug: google-cloud-pubsub-compute-message-stats-response
- name: ComputeTimeCursorRequest
  property_count: 2
  slug: google-cloud-pubsub-compute-time-cursor-request
- name: ComputeTimeCursorResponse
  property_count: 1
  slug: google-cloud-pubsub-compute-time-cursor-response
- name: CreateSnapshotRequest
  property_count: 3
  slug: google-cloud-pubsub-create-snapshot-request
- name: ListOperationsResponse
  property_count: 3
  slug: google-cloud-pubsub-list-operations-response
- name: ListPartitionCursorsResponse
  property_count: 2
  slug: google-cloud-pubsub-list-partition-cursors-response
- name: Operation
  property_count: 5
  slug: google-cloud-pubsub-operation
- name: Policy
  property_count: 3
  slug: google-cloud-pubsub-policy
- name: Reservation
  property_count: 2
  slug: google-cloud-pubsub-reservation
- name: Schema
  property_count: 6
  slug: google-cloud-pubsub-schema
- name: SeekSubscriptionRequest
  property_count: 2
  slug: google-cloud-pubsub-seek-subscription-request
- name: Snapshot
  property_count: 4
  slug: google-cloud-pubsub-snapshot
- name: Subscription
  property_count: 22
  slug: google-cloud-pubsub-subscription
- name: Google Cloud Pub/Sub Topic
  property_count: 7
  slug: google-cloud-pubsub-topic
jsonld:
- class_count: 15
  name: Google Cloud Pubsub Context
  property_count: 1
  slug: google-cloud-pubsub-context
layout: provider
mcp_servers:
- description: Remote MCP server at pubsub.googleapis.com requiring OAuth; 15 tools listed.
  name: Google Cloud Pub/Sub remote MCP server
  slug: google-cloud-pub-sub-remote-mcp-server
modified: '2026-05-30'
name: Google Cloud Pub/Sub
nav: Providers
network: true
overview: 'Google Cloud Pub/Sub publishes 4 API contracts indexed on the [APIs.io](https://apis.io/) network, including Admin API, Cursor API, Projects API, and 1 more. Tagged areas include Event-Driven, Google Cloud, Messaging, and Pub/Sub.


  The Google Cloud Pub/Sub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Google Cloud Pub/Sub''s developer surface includes support, engineering blog, CLI, changelog, sandbox, documentation, API reference, and 46 more developer resources.'
plans:
- name: Google Cloud Pub/Sub Plans Pricing
  plan_count: 3
  slug: google-cloud-pubsub-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 10
  name: Google Cloud Pub/Sub Rate Limits
  slug: google-cloud-pubsub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Google Cloud Pub/Sub — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: google-cloud-pubsub-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Pub/Sub — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-pubsub-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Google Cloud Pub/Sub API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 6
  slug: google-cloud-pubsub-rules
scopes:
- name: Google Cloud Pub/Sub Scopes
  scope_count: 2
  slug: google-cloud-pubsub-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 73.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.7
  coverage:
    artifact_dirs: 39
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.1
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 77.9
    developer_ergonomics: 80.8
    discoverability: 73.3
    operational_transparency: 71.4
  previous_composite: 66.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-pubsub/google-cloud-pubsub-2026-06-20T182128.png
security:
- kind: authentication
  name: Google Cloud Pub/Sub Authentication
  slug: google-cloud-pubsub-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Pub/Sub Domain Security
  slug: google-cloud-pubsub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Pub/Sub Vulnerability Disclosure
  slug: google-cloud-pubsub-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Google Cloud Pub/Sub Trust Center
  slug: google-cloud-pubsub-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 3
skills:
- name: publish-messages
  slug: google-cloud-pubsub-publish-messages
  url: https://artifacts.apis.io/google-cloud-pubsub/skills/google-cloud-pubsub-publish-messages.md
- name: publish-topic
  slug: google-cloud-pubsub-publish-skill
  url: https://artifacts.apis.io/google-cloud-pubsub/skills/google-cloud-pubsub-publish-skill.md
- name: pull-and-acknowledge
  slug: google-cloud-pubsub-pull-and-acknowledge
  url: https://artifacts.apis.io/google-cloud-pubsub/skills/google-cloud-pubsub-pull-and-acknowledge.md
slug: google-cloud-pubsub
tags:
- Event-Driven
- Google Cloud
- Messaging
- Pub/Sub
website: https://cloud.google.com/pubsub
---
