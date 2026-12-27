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
    error_semantics: false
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
  score: 19.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: RabbitMQ Agentic Access
  operation_count: 45
  slug: rabbitmq-agentic-access
  summary_line: 45 operations · 18 acting
api_count: 1
apis:
- description: AMQP 0-9-1 messaging protocol for producing and consuming messages via exchanges, queues, and bindings with support for multiple exchange types, message acknowledgment, and consumer groups.
  name: RabbitMQ AMQP Messaging API
  slug: rabbitmq-amqp-messaging-api
- baseURL: http://localhost:15672/api
  baseurl_source: declared
  description: The Bindings API from RabbitMQ — 2 operation(s) for bindings.
  name: RabbitMQ Bindings API
  phrasing_intents:
  - id: listBindings
    intent: List all exchange-to-queue bindings
    question: Which exchanges bind to which queues in my RabbitMQ cluster?
  - id: listBindingsBetween
    intent: List bindings between an exchange and a queue
    question: What routing keys bind a specific exchange to a queue?
  - id: createBinding
    intent: Bind an exchange to a queue
    question: How do I route messages from an exchange to a queue?
  phrasing_ops: 3
  slug: rabbitmq-bindings-api
- baseURL: http://localhost:15672/api
  baseurl_source: declared
  description: The Channels API from RabbitMQ — 1 operation(s) for channels.
  name: RabbitMQ Channels API
  phrasing_intents:
  - id: listChannels
    intent: List channels on a node
    question: Which channels are open on my RabbitMQ node?
  phrasing_ops: 1
  slug: rabbitmq-channels-api
- baseURL: http://localhost:15672/api
  baseurl_source: declared
  description: The Connections API from RabbitMQ — 2 operation(s) for connections.
  name: RabbitMQ Connections API
  phrasing_intents:
  - id: listConnections
    intent: List client connections to the broker
    question: Which clients are connected to my RabbitMQ broker right now?
  - id: getConnection
    intent: Get one connection
    question: How do I look up a single connection by name?
  - id: deleteConnection
    intent: Close a client connection
    question: How do I force a client to disconnect from the broker?
  phrasing_ops: 3
  slug: rabbitmq-connections-api
- baseURL: http://localhost:15672/api
  baseurl_source: declared
  description: The Definitions API from RabbitMQ — 1 operation(s) for definitions.
  name: RabbitMQ Definitions API
  phrasing_intents:
  - id: getDefinitions
    intent: Export RabbitMQ definitions
    question: How do I export the current exchanges, queues and users from a RabbitMQ cluster?
  - id: postDefinitions
    intent: Import RabbitMQ definitions
    question: How do I bulk import exchanges, queues and users into a cluster?
  phrasing_ops: 2
  slug: rabbitmq-definitions-api
- baseURL: http://localhost:15672/api
  baseurl_source: declared
  description: The Exchanges API from RabbitMQ — 4 operation(s) for exchanges.
  name: RabbitMQ Exchanges API
  phrasing_intents:
  - id: listExchanges
    intent: List all exchanges in the cluster
    question: Which exchanges exist across the whole RabbitMQ cluster?
  - id: listExchangesInVhost
    intent: List exchanges in a virtual host
    question: What exchanges live in a particular virtual host?
  - id: getExchange
    intent: Get an exchange's details
    question: What type and durability is a specific exchange?
  - id: createExchange
    intent: Create an exchange
    question: How do I create a new fanout exchange?
  - id: deleteExchange
    intent: Delete an exchange
    question: How do I remove an exchange?
  - id: publishMessage
    intent: Publish a message to an exchange
    question: How do I publish a JSON payload to an exchange?
  phrasing_ops: 6
  slug: rabbitmq-exchanges-api
- baseURL: http://localhost:15672/api
  baseurl_source: declared
  description: The Health API from RabbitMQ — 2 operation(s) for health.
  name: RabbitMQ Health API
  phrasing_intents:
  - id: healthCheckAlarms
    intent: Check cluster-wide alarms
    question: Are there any cluster-wide alarms on my RabbitMQ cluster?
  - id: healthCheckLocalAlarms
    intent: Check node alarms
    question: Is my RabbitMQ node raising any alarms?
  phrasing_ops: 2
  slug: rabbitmq-health-api
- baseURL: http://localhost:15672/api
  baseurl_source: declared
  description: The Nodes API from RabbitMQ — 2 operation(s) for nodes.
  name: RabbitMQ Nodes API
  phrasing_intents:
  - id: listNodes
    intent: List nodes in the cluster
    question: Which nodes are part of my RabbitMQ cluster?
  - id: getNode
    intent: Get a node's details
    question: What is the status of a specific node?
  phrasing_ops: 2
  slug: rabbitmq-nodes-api
- baseURL: http://localhost:15672/api
  baseurl_source: declared
  description: The Overview API from RabbitMQ — 2 operation(s) for overview.
  name: RabbitMQ Overview API
  phrasing_intents:
  - id: getOverview
    intent: Get the cluster overview
    question: How many nodes and queues does my cluster have?
  - id: getClusterName
    intent: Get the cluster name
    question: What is the name of this cluster?
  - id: setClusterName
    intent: Rename the cluster
    question: How do I rename a cluster?
  phrasing_ops: 3
  slug: rabbitmq-overview-api
- baseURL: http://localhost:15672/api
  baseurl_source: declared
  description: The Permissions API from RabbitMQ — 1 operation(s) for permissions.
  name: RabbitMQ Permissions API
  phrasing_intents:
  - id: getUserPermissions
    intent: Get a user's permissions on a vhost
    question: What permissions does a user have on a virtual host?
  - id: setUserPermissions
    intent: Set a user's permissions on a vhost
    question: How do I give a user read and write access to a vhost?
  - id: deleteUserPermissions
    intent: Remove a user's permissions on a vhost
    question: How do I revoke all permissions a user has on a vhost?
  phrasing_ops: 3
  slug: rabbitmq-permissions-api
- baseURL: http://localhost:15672/api
  baseurl_source: declared
  description: The Policies API from RabbitMQ — 2 operation(s) for policies.
  name: RabbitMQ Policies API
  phrasing_intents:
  - id: listPolicies
    intent: List policies in a vhost
    question: Which policies are defined on a virtual host?
  - id: getPolicy
    intent: Get a policy
    question: What pattern and priority does one policy in a vhost have?
  - id: createPolicy
    intent: Create or update a vhost policy
    question: How do I apply a queue configuration pattern to a vhost?
  - id: deletePolicy
    intent: Delete a policy
    question: How do I remove a policy from a vhost?
  phrasing_ops: 4
  slug: rabbitmq-policies-api
- baseURL: http://localhost:15672/api
  baseurl_source: declared
  description: The Queues API from RabbitMQ — 5 operation(s) for queues.
  name: RabbitMQ Queues API
  phrasing_intents:
  - id: listQueues
    intent: List all queues in the cluster
    question: Which queues exist across the whole RabbitMQ cluster?
  - id: listQueuesInVhost
    intent: List queues in one virtual host
    question: What queues live in a particular virtual host?
  - id: getQueue
    intent: Get a queue's details
    question: How many messages are waiting in a queue?
  - id: createQueue
    intent: Create a queue
    question: How do I create a new queue in a virtual host?
  - id: deleteQueue
    intent: Delete a queue
    question: How do I remove a queue I no longer need?
  - id: getMessages
    intent: Read messages from a queue
    question: How do I read messages off a queue without deleting them?
  - id: purgeQueue
    intent: Purge a queue's messages
    question: How do I clear all messages out of a queue?
  phrasing_ops: 7
  slug: rabbitmq-queues-api
- baseURL: http://localhost:15672/api
  baseurl_source: declared
  description: The Users API from RabbitMQ — 3 operation(s) for users.
  name: RabbitMQ Users API
  phrasing_intents:
  - id: listUsers
    intent: List all users on the broker
    question: Which users exist on my RabbitMQ broker?
  - id: getUser
    intent: Get a user's details
    question: What tags does a particular user have?
  - id: createUser
    intent: Create or update a user
    question: How do I create a new user with a password?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from the broker?
  - id: whoami
    intent: Show the current user
    question: Which user am I authenticated as?
  phrasing_ops: 5
  slug: rabbitmq-users-api
- baseURL: http://localhost:15672/api
  baseurl_source: declared
  description: The Virtual Hosts API from RabbitMQ — 2 operation(s) for virtual hosts.
  name: RabbitMQ Virtual Hosts API
  phrasing_intents:
  - id: listVhosts
    intent: List virtual hosts
    question: Which virtual hosts exist in my RabbitMQ cluster?
  - id: getVhost
    intent: Get a virtual host
    question: What tags and tracing settings does a particular vhost have?
  - id: createVhost
    intent: Create a virtual host
    question: How do I create a new virtual host for a tenant?
  - id: deleteVhost
    intent: Delete a virtual host
    question: Can I remove a virtual host I no longer use?
  phrasing_ops: 4
  slug: rabbitmq-virtual-hosts-api
artifact_total: 38
asyncapis:
- description: RabbitMQ messaging via AMQP 0-9-1 protocol. Producers publish messages to exchanges which route them to queues based on bindings and routing keys. Consumers subscribe to queues to receive messages.
  name: RabbitMQ AMQP Messaging API
  slug: rabbitmq-messaging
collections:
- collection_type: open
  name: RabbitMQ Management HTTP Bindings API
  slug: open-rabbitmq-bindings-api
- collection_type: open
  name: RabbitMQ Management HTTP Bindings Channels API
  slug: open-rabbitmq-channels-api
- collection_type: open
  name: RabbitMQ Management HTTP Bindings Connections API
  slug: open-rabbitmq-connections-api
- collection_type: open
  name: RabbitMQ Management HTTP Bindings Definitions API
  slug: open-rabbitmq-definitions-api
- collection_type: open
  name: RabbitMQ Management HTTP Bindings Exchanges API
  slug: open-rabbitmq-exchanges-api
- collection_type: open
  name: RabbitMQ Management HTTP Bindings Health API
  slug: open-rabbitmq-health-api
- collection_type: open
  name: RabbitMQ Management HTTP API
  slug: open-rabbitmq-management
- collection_type: open
  name: RabbitMQ Management HTTP Bindings Nodes API
  slug: open-rabbitmq-nodes-api
- collection_type: open
  name: RabbitMQ Management HTTP Bindings Overview API
  slug: open-rabbitmq-overview-api
- collection_type: open
  name: RabbitMQ Management HTTP Bindings Permissions API
  slug: open-rabbitmq-permissions-api
- collection_type: open
  name: RabbitMQ Management HTTP Bindings Policies API
  slug: open-rabbitmq-policies-api
- collection_type: open
  name: RabbitMQ Management HTTP Bindings Queues API
  slug: open-rabbitmq-queues-api
- collection_type: open
  name: RabbitMQ Management HTTP Bindings Users API
  slug: open-rabbitmq-users-api
- collection_type: open
  name: RabbitMQ Management HTTP Bindings Virtual Hosts API
  slug: open-rabbitmq-virtual-hosts-api
common:
- group: other
  href: https://artifacts.apis.io/rabbitmq/capabilities/rabbitmq-capability-edges.yml
  title: RabbitMQ Business Capability Map
  type: CapabilityMap
  url: capabilities/rabbitmq-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/rabbitmq/plans/rabbitmq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rabbitmq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rabbitmq/rate-limits/rabbitmq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rabbitmq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rabbitmq/finops/rabbitmq-finops.yml
  title: ''
  type: FinOps
  url: finops/rabbitmq-finops.yml
- group: agent
  href: https://artifacts.apis.io/rabbitmq/agentic-access/rabbitmq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rabbitmq-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rabbitmq/security/rabbitmq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rabbitmq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rabbitmq/authentication/rabbitmq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rabbitmq-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rabbitmq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rabbitmq
- group: operate
  title: ''
  type: Community
  url: https://www.rabbitmq.com/community.html
- group: operate
  title: ''
  type: Support
  url: https://www.rabbitmq.com/contact.html
- group: company
  title: ''
  type: Blog
  url: https://www.rabbitmq.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.rabbitmq.com/
created: '2024-01-01'
description: RabbitMQ is a widely deployed open source message broker. It supports multiple messaging protocols and can be deployed in distributed and federated configurations to meet high-scale, high-availability requirements.
finops:
- has_sources: false
  method: generated
  name: RabbitMQ Finops
  primary_unit: request
  service_category: API
  slug: rabbitmq-finops
  template: true
image: https://www.rabbitmq.com/img/rabbitmq-logo.svg
json_schemas:
- name: RabbitMQ Message
  property_count: 6
  slug: rabbitmq-message
layout: provider
modified: '2026-05-19'
name: RabbitMQ
nav: Providers
network: true
overview: 'RabbitMQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including AMQP Messaging API, Bindings API, Channels API, and 11 more. Tagged areas include Queues, RabbitMQ, AMQP, Distributed Systems, and Event Streaming.


  The RabbitMQ catalog on APIs.io includes 1 event-driven AsyncAPI specification and 2 Spectral governance rulesets.


  RabbitMQ''s developer surface includes authentication, support, engineering blog, and 10 more developer resources.'
plans:
- name: RabbitMQ Plans Pricing
  plan_count: 3
  slug: rabbitmq-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: RabbitMQ Rate Limits
  slug: rabbitmq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 28
  extends:
  - spectral:asyncapi
  name: RabbitMQ — asyncapi rules
  rule_count: 1
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 1
  slug: rabbitmq-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RabbitMQ — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: rabbitmq-jsonschema-spectral-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 28.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.37
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.9
    catalog_earned_first_party: 0.0
    catalog_gap: 67.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.8
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/rabbitmq/rabbitmq-2026-06-20T192503.png
security:
- kind: authentication
  name: RabbitMQ Authentication
  slug: rabbitmq-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: RabbitMQ Domain Security
  slug: rabbitmq-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rabbitmq
tags:
- Queues
- RabbitMQ
- AMQP
- Distributed Systems
- Event Streaming
- Message Broker
- Messaging
- Real-Time
website: https://www.rabbitmq.com/
---
