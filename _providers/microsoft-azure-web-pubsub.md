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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 2
  name: Azure Web PubSub Agentic Access
  operation_count: 88
  slug: microsoft-azure-web-pubsub-agentic-access
  summary_line: 88 operations · 56 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: wss://{instance}.webpubsub.azure.com
  baseurl_source: declared
  description: AsyncAPI 2.6 description of the Azure Web PubSub client WebSocket subprotocols (json.webpubsub.azure.v1 and json.reliable.webpubsub.azure.v1) and the CloudEvents 1.0 HTTP upstream contract used by the
  name: Azure Web PubSub Client and Upstream Events
  slug: azure-web-pubsub-client-and-upstream-events
- baseURL: https://{instance}.webpubsub.azure.com
  baseurl_source: declared
  description: The general API from Azure Web PubSub — 1 operation(s) for general.
  name: Azure Web PubSub General API
  phrasing_intents:
  - id: GetServiceStatus
    intent: Check the Web PubSub service health
    question: Is the Web PubSub service up and responding?
  phrasing_ops: 1
  slug: microsoft-azure-web-pubsub-general-api
- baseURL: wss://{instance}.webpubsub.azure.com
  baseurl_source: declared
  description: The webpubsub API from Azure Web PubSub — 46 operation(s) for webpubsub.
  name: Azure Web PubSub Webpubsub API
  phrasing_intents:
  - id: AddConnectionsToGroups
    intent: Add connections to groups
    question: How do I add a filtered set of connections to several groups at once?
  - id: CloseAllConnections
    intent: Close all connections in a hub
    question: How do I kick every client out of a hub at once?
  - id: GenerateClientToken
    intent: Generate a client connection token
    question: How do I give a user a token to connect to my Web PubSub hub?
  - id: RemoveConnectionsFromGroups
    intent: Remove connections from groups
    question: How do I take a filtered set of connections out of several groups?
  - id: SendToAll
    intent: Broadcast to all connected clients
    question: How do I send a message to every client connected to a hub?
  - id: CloseConnection
    intent: Close a single client connection
    question: How do I disconnect one client from a hub?
  - id: ConnectionExists
    intent: Check if a connection exists
    question: Is a particular client connection still connected to my hub?
  - id: SendToConnection
    intent: Send a message to one connection
    question: How do I send a private message to a single client connection?
  phrasing_ops: 68
  slug: microsoft-azure-web-pubsub-webpubsub-api
arazzos:
- description: Verify a connection exists before closing it, branching on whether it is present.
  name: Azure Web PubSub Check then Close Connection
  slug: microsoft-azure-web-pubsub-check-then-close-connection-workflow
- description: Confirm a connection exists, then send a targeted message to just that connection.
  name: Azure Web PubSub Direct Connection Message
  slug: microsoft-azure-web-pubsub-direct-connection-message-workflow
- description: Grant a connection a group permission, then deliver a message to that user.
  name: Azure Web PubSub Grant Permission then Send to User
  slug: microsoft-azure-web-pubsub-grant-permission-and-send-to-user-workflow
- description: Check whether a connection already holds a permission, granting it only when absent.
  name: Azure Web PubSub Grant Permission if Missing
  slug: microsoft-azure-web-pubsub-grant-permission-if-missing-workflow
- description: Only broadcast to a group when it currently has connected members.
  name: Azure Web PubSub Broadcast to Group if Active
  slug: microsoft-azure-web-pubsub-group-broadcast-if-active-workflow
- description: Broadcast a final warning to a group, then close every connection in that group.
  name: Azure Web PubSub Warn Group and Tear Down
  slug: microsoft-azure-web-pubsub-group-warn-and-teardown-workflow
- description: Add a connection to a group, broadcast a message to that group, then remove the connection.
  name: Azure Web PubSub Join Group, Send, then Leave
  slug: microsoft-azure-web-pubsub-join-group-and-send-workflow
- description: Send a user a message only when they currently have at least one live connection.
  name: Azure Web PubSub Notify User if Online
  slug: microsoft-azure-web-pubsub-notify-user-if-online-workflow
- description: Mint a client token, add the connection to a group, and announce the join to that group.
  name: Azure Web PubSub Provision Client and Join Group
  slug: microsoft-azure-web-pubsub-provision-client-and-join-group-workflow
- description: Revoke a connection's group permission, then forcibly close that connection.
  name: Azure Web PubSub Revoke Permission and Evict Connection
  slug: microsoft-azure-web-pubsub-revoke-permission-and-evict-workflow
- description: Mint a client access token for a hub and immediately broadcast a message to every connection.
  name: Azure Web PubSub Generate Token then Broadcast
  slug: microsoft-azure-web-pubsub-token-then-broadcast-workflow
- description: Add a user to a group and welcome them with a targeted message in one flow.
  name: Azure Web PubSub Onboard User to Group
  slug: microsoft-azure-web-pubsub-user-onboard-to-group-workflow
artifact_total: 47
asyncapis:
- description: Azure Web PubSub is a fully managed real-time messaging service from Microsoft Azure that lets clients exchange publish/subscribe messages over WebSockets without operating WebSocket infrastructure. C
  name: Azure Web PubSub
  slug: microsoft-azure-web-pubsub-asyncapi
collections:
- collection_type: postman
  name: Azure Web PubSub Service Data Plane REST ClientToken API
  slug: postman-microsoft-azure-web-pubsub-clienttoken-api
- collection_type: postman
  name: Azure Web PubSub Service Data Plane REST ClientToken Hub API
  slug: postman-microsoft-azure-web-pubsub-hub-api
- collection_type: postman
  name: Azure Web PubSub Service Data Plane REST ClientToken Permission API
  slug: postman-microsoft-azure-web-pubsub-permission-api
- collection_type: open
  name: Azure Web PubSub Service Data Plane REST ClientToken API
  slug: open-microsoft-azure-web-pubsub-clienttoken-api
- collection_type: open
  name: Azure Web PubSub Service Data Plane REST ClientToken Hub API
  slug: open-microsoft-azure-web-pubsub-hub-api
- collection_type: open
  name: Azure Web PubSub Service Data Plane REST ClientToken Permission API
  slug: open-microsoft-azure-web-pubsub-permission-api
- collection_type: open
  name: Azure Web PubSub Service Data Plane REST API
  slug: open-microsoft-azure-web-pubsub
common:
- group: other
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/capabilities/microsoft-azure-web-pubsub-capability-edges.yml
  title: Azure Web PubSub Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-azure-web-pubsub-capability-edges.yml
- group: auth
  title: ''
  type: Compliance
  url: https://servicetrust.microsoft.com/
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/security/microsoft-azure-web-pubsub-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-azure-web-pubsub-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/security/microsoft-azure-web-pubsub-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-azure-web-pubsub-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/well-known/microsoft-azure-web-pubsub-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-azure-web-pubsub-www-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/well-known/microsoft-azure-web-pubsub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-azure-web-pubsub-well-known.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/rate-limits/microsoft-azure-web-pubsub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-azure-web-pubsub-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/rules/microsoft-azure-web-pubsub-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-web-pubsub-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/rules/microsoft-azure-web-pubsub-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-azure-web-pubsub-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/json-ld/microsoft-azure-web-pubsub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-azure-web-pubsub-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/vocabulary/microsoft-azure-web-pubsub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-azure-web-pubsub-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/data-model/microsoft-azure-web-pubsub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-azure-web-pubsub-data-model.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/cli/microsoft-azure-web-pubsub-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-azure-web-pubsub-cli.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/changelog/microsoft-azure-web-pubsub-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-azure-web-pubsub-changelog.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/conventions/microsoft-azure-web-pubsub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-azure-web-pubsub-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/lifecycle/microsoft-azure-web-pubsub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-azure-web-pubsub-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/errors/microsoft-azure-web-pubsub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-azure-web-pubsub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/conformance/microsoft-azure-web-pubsub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-azure-web-pubsub-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/llms/microsoft-azure-web-pubsub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-azure-web-pubsub-llms.txt
- group: other
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/hosts/microsoft-azure-web-pubsub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-azure-web-pubsub-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/vendors/microsoft-azure-web-pubsub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-azure-web-pubsub-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/packages/microsoft-azure-web-pubsub-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-azure-web-pubsub-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/scopes/microsoft-azure-web-pubsub-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-azure-web-pubsub-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/plans/microsoft-azure-web-pubsub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-azure-web-pubsub-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/finops/microsoft-azure-web-pubsub-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-azure-web-pubsub-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/azure-web-pubsub/overview
- group: agent
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/agentic-access/microsoft-azure-web-pubsub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-azure-web-pubsub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/security/microsoft-azure-web-pubsub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-azure-web-pubsub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/authentication/microsoft-azure-web-pubsub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-azure-web-pubsub-authentication.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/arazzo/microsoft-azure-web-pubsub-check-then-close-connection-workflow.yml
  title: Azure Web PubSub Check then Close Connection
  type: Arazzo
  url: arazzo/microsoft-azure-web-pubsub-check-then-close-connection-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/arazzo/microsoft-azure-web-pubsub-direct-connection-message-workflow.yml
  title: Azure Web PubSub Direct Connection Message
  type: Arazzo
  url: arazzo/microsoft-azure-web-pubsub-direct-connection-message-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/arazzo/microsoft-azure-web-pubsub-grant-permission-and-send-to-user-workflow.yml
  title: Azure Web PubSub Grant Permission then Send to User
  type: Arazzo
  url: arazzo/microsoft-azure-web-pubsub-grant-permission-and-send-to-user-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/arazzo/microsoft-azure-web-pubsub-grant-permission-if-missing-workflow.yml
  title: Azure Web PubSub Grant Permission if Missing
  type: Arazzo
  url: arazzo/microsoft-azure-web-pubsub-grant-permission-if-missing-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/arazzo/microsoft-azure-web-pubsub-group-broadcast-if-active-workflow.yml
  title: Azure Web PubSub Broadcast to Group if Active
  type: Arazzo
  url: arazzo/microsoft-azure-web-pubsub-group-broadcast-if-active-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/arazzo/microsoft-azure-web-pubsub-group-warn-and-teardown-workflow.yml
  title: Azure Web PubSub Warn Group and Tear Down
  type: Arazzo
  url: arazzo/microsoft-azure-web-pubsub-group-warn-and-teardown-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/arazzo/microsoft-azure-web-pubsub-join-group-and-send-workflow.yml
  title: Azure Web PubSub Join Group, Send, then Leave
  type: Arazzo
  url: arazzo/microsoft-azure-web-pubsub-join-group-and-send-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/arazzo/microsoft-azure-web-pubsub-notify-user-if-online-workflow.yml
  title: Azure Web PubSub Notify User if Online
  type: Arazzo
  url: arazzo/microsoft-azure-web-pubsub-notify-user-if-online-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/arazzo/microsoft-azure-web-pubsub-provision-client-and-join-group-workflow.yml
  title: Azure Web PubSub Provision Client and Join Group
  type: Arazzo
  url: arazzo/microsoft-azure-web-pubsub-provision-client-and-join-group-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/arazzo/microsoft-azure-web-pubsub-revoke-permission-and-evict-workflow.yml
  title: Azure Web PubSub Revoke Permission and Evict Connection
  type: Arazzo
  url: arazzo/microsoft-azure-web-pubsub-revoke-permission-and-evict-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/arazzo/microsoft-azure-web-pubsub-token-then-broadcast-workflow.yml
  title: Azure Web PubSub Generate Token then Broadcast
  type: Arazzo
  url: arazzo/microsoft-azure-web-pubsub-token-then-broadcast-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-azure-web-pubsub/arazzo/microsoft-azure-web-pubsub-user-onboard-to-group-workflow.yml
  title: Azure Web PubSub Onboard User to Group
  type: Arazzo
  url: arazzo/microsoft-azure-web-pubsub-user-onboard-to-group-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: company
  title: ''
  type: Website
  url: https://azure.microsoft.com/en-us/products/web-pubsub
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/azure/azure-web-pubsub/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/azure/azure-web-pubsub/quickstart-serverless
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/azure/azure-web-pubsub/howto-generate-client-access-url
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/details/web-pubsub/
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://azure.microsoft.com/en-us/support/legal/sla/web-pubsub/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: company
  title: ''
  type: Blog
  url: https://devblogs.microsoft.com/azure-sdk/
- group: operate
  title: ''
  type: Support
  url: https://azure.microsoft.com/en-us/support/options/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://azure.microsoft.com/en-us/support/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: start
  title: ''
  type: Signup
  url: https://azure.microsoft.com/en-us/free
- group: start
  title: ''
  type: Login
  url: https://portal.azure.com
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/azure/azure-web-pubsub/reference-server-sdk-js
- group: build
  title: ''
  type: SDK - JavaScript
  url: https://www.npmjs.com/package/@azure/web-pubsub
- group: build
  title: ''
  type: SDK - Python
  url: https://pypi.org/project/azure-messaging-webpubsubservice/
- group: build
  title: ''
  type: SDK - .NET
  url: https://www.nuget.org/packages/Azure.Messaging.WebPubSub
- group: build
  title: ''
  type: SDK - Java
  url: https://learn.microsoft.com/en-us/java/api/overview/azure/messaging-webpubsub-readme
- group: build
  title: ''
  type: SDK - Go
  url: https://pkg.go.dev/github.com/Azure/azure-sdk-for-go/sdk/messaging/azwebpubsub
- group: build
  title: ''
  type: CLI Tools
  url: https://learn.microsoft.com/en-us/cli/azure/webpubsub
- group: operate
  title: ''
  type: ChangeLog
  url: https://azure.microsoft.com/en-us/updates/?product=web-pubsub
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Azure
- group: build
  title: ''
  type: GitHub Samples
  url: https://github.com/Azure/azure-webpubsub
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/azure-webpubsub
- group: operate
  title: ''
  type: Community
  url: https://learn.microsoft.com/en-us/answers/tags/371/azure-web-pubsub
- group: operate
  title: ''
  type: FAQ
  url: https://learn.microsoft.com/en-us/azure/azure-web-pubsub/resource-faq
- group: operate
  title: ''
  type: RateLimits
  url: https://learn.microsoft.com/en-us/azure/azure-web-pubsub/concept-billing-model
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/rest/api/webpubsub/
created: '2026-03-13'
description: Azure Web PubSub is a fully-managed service that enables building real-time, two-way messaging applications using publish-subscribe patterns over WebSockets. It supports broadcasting messages to clients in groups, sending messages to specific connections or users, and integrating with serverless event handlers for scalable real-time experiences.
finops:
- has_sources: true
  method: derived
  name: Azure Web PubSub Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-azure-web-pubsub-finops
  template: true
image: https://azure.microsoft.com/svghandler/web-pubsub/
json_schemas:
- name: AddToGroupsRequest
  property_count: 2
  slug: microsoft-azure-web-pubsub-add-to-groups-request
- name: ClientTokenResponse
  property_count: 1
  slug: microsoft-azure-web-pubsub-client-token-response
- name: GroupMemberPagedValues
  property_count: 2
  slug: microsoft-azure-web-pubsub-group-member-paged-values
- name: NameAvailabilityParameters
  property_count: 2
  slug: microsoft-azure-web-pubsub-name-availability-parameters
- name: OperationList
  property_count: 2
  slug: microsoft-azure-web-pubsub-operation-list
- name: PrivateEndpointConnectionList
  property_count: 2
  slug: microsoft-azure-web-pubsub-private-endpoint-connection-list
- name: RemoveFromGroupsRequest
  property_count: 2
  slug: microsoft-azure-web-pubsub-remove-from-groups-request
- name: SharedPrivateLinkResourceList
  property_count: 2
  slug: microsoft-azure-web-pubsub-shared-private-link-resource-list
- name: SkuList
  property_count: 2
  slug: microsoft-azure-web-pubsub-sku-list
- name: WebPubSubKeys
  property_count: 4
  slug: microsoft-azure-web-pubsub-web-pub-sub-keys
jsonld:
- class_count: 93
  name: Microsoft Azure Web Pubsub Context
  property_count: 122
  slug: microsoft-azure-web-pubsub-context
layout: provider
modified: '2026-11-05'
name: Azure Web PubSub
nav: Providers
network: true
overview: 'Azure Web PubSub publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Client and Upstream Events, General API, and Webpubsub API. Tagged areas include Messaging, Pub/Sub, Real-Time, Serverless, and WebSocket.


  The Azure Web PubSub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Azure Web PubSub''s developer surface includes CLI, changelog, authentication, developer portal, documentation, getting-started guide, pricing, and 65 more developer resources.'
plans:
- name: Azure Web PubSub Plans Pricing
  plan_count: 3
  slug: microsoft-azure-web-pubsub-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 9
  name: Azure Web PubSub Rate Limits
  slug: microsoft-azure-web-pubsub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Azure Web PubSub — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: microsoft-azure-web-pubsub-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Azure Web PubSub API Rules
  rule_count: 52
  severity_counts:
    error: 40
    hint: 0
    info: 4
    warn: 8
  slug: microsoft-azure-web-pubsub-rules
scopes:
- name: Azure Web PubSub Scopes
  scope_count: 2
  slug: microsoft-azure-web-pubsub-scopes
  summary_line: 2 scopes · implicit
score:
  band: exemplar
  composite: 69.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.03
  coverage:
    artifact_dirs: 43
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 58.6
    developer_ergonomics: 75.0
    discoverability: 83.9
    operational_transparency: 71.4
  previous_composite: 69.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-azure-web-pubsub/microsoft-azure-web-pubsub-2026-06-20T185444.png
security:
- kind: authentication
  name: Azure Web PubSub Authentication
  slug: microsoft-azure-web-pubsub-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Azure Web PubSub Domain Security
  slug: microsoft-azure-web-pubsub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Azure Web PubSub Vulnerability Disclosure
  slug: microsoft-azure-web-pubsub-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Azure Web PubSub Trust Center
  slug: microsoft-azure-web-pubsub-trust-center
  summary_line: ISO 27017, ISO 27018, ISO 27701, ISO 42001, SOC 1, SOC 2, SOC 3, FedRAMP, HIPAA / HITECH, HITRUST
skill_count: 2
skills:
- name: broadcast-to-group
  slug: microsoft-azure-web-pubsub-broadcast-to-group
  url: https://artifacts.apis.io/microsoft-azure-web-pubsub/skills/microsoft-azure-web-pubsub-broadcast-to-group.md
- name: issue-client-access
  slug: microsoft-azure-web-pubsub-issue-client-access
  url: https://artifacts.apis.io/microsoft-azure-web-pubsub/skills/microsoft-azure-web-pubsub-issue-client-access.md
slug: microsoft-azure-web-pubsub
tags:
- Messaging
- Pub/Sub
- Real-Time
- Serverless
- WebSocket
website: https://azure.microsoft.com/en-us/products/web-pubsub
---
