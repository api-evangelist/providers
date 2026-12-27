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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: HiveMQ Agentic Access
  operation_count: 30
  slug: hivemq-agentic-access
  summary_line: 30 operations · 14 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: MQTT 3.x and MQTT 5 messaging endpoints exposed over WebSocket for browser and edge clients to publish and subscribe to topics. Used by web dashboards and JavaScript IoT clients to interact with the H
  name: HiveMQ MQTT over WebSocket
  slug: mqtt-websocket
- baseURL: http://127.0.0.1:8888
  baseurl_source: declared
  description: The Data Hub API from HiveMQ — 4 operation(s) for data hub.
  name: HiveMQ Data Hub API
  phrasing_intents:
  - id: listDataHubSchemas
    intent: List Data Hub schemas
    question: Which schemas are defined in my Data Hub?
  - id: createDataHubSchema
    intent: Create a Data Hub schema
    question: How do I register a new schema in Data Hub?
  - id: getDataHubSchema
    intent: Get a Data Hub schema
    question: What does a specific Data Hub schema contain?
  - id: deleteDataHubSchema
    intent: Delete a Data Hub schema
    question: Can I remove a schema from Data Hub?
  - id: listDataHubPolicies
    intent: List Data Hub policies
    question: Which Data Hub policies are in place?
  - id: createDataHubPolicy
    intent: Create a Data Hub policy
    question: How do I add a new policy to Data Hub?
  - id: getDataHubPolicy
    intent: Get a Data Hub policy
    question: What does a specific Data Hub policy look like?
  - id: updateDataHubPolicy
    intent: Update a Data Hub policy
    question: Can I change an existing Data Hub policy?
  phrasing_ops: 9
  slug: hivemq-data-hub-api
- baseURL: http://127.0.0.1:8888
  baseurl_source: declared
  description: The Management API from HiveMQ — 9 operation(s) for management.
  name: HiveMQ Management API
  phrasing_intents:
  - id: listBackups
    intent: List broker backups
    question: Which broker backups are available?
  - id: createBackup
    intent: Create a broker backup
    question: How do I back up the broker?
  - id: getBackup
    intent: Get a broker backup
    question: What is the status of a specific backup?
  - id: deleteBackup
    intent: Delete a broker backup
    question: How do I delete an old backup?
  - id: restoreBackup
    intent: Restore the broker from a backup
    question: How do I restore the broker from a backup?
  - id: downloadBackup
    intent: Download a broker backup file
    question: Can I download a broker backup as a file?
  - id: listDiagnosticArchives
    intent: List diagnostic archives
    question: Which diagnostic archives exist?
  - id: createDiagnosticArchive
    intent: Create a diagnostic archive
    question: How do I create a diagnostic archive?
  phrasing_ops: 15
  slug: hivemq-management-api
- baseURL: http://127.0.0.1:8888
  baseurl_source: declared
  description: The Mqtt API from HiveMQ — 5 operation(s) for mqtt.
  name: HiveMQ Mqtt API
  phrasing_intents:
  - id: listMqttClients
    intent: List MQTT clients connected to the broker
    question: Which MQTT clients are currently connected to my HiveMQ broker?
  - id: getMqttClient
    intent: Get details of one MQTT client
    question: What details are available for a specific MQTT client?
  - id: disconnectMqttClient
    intent: Disconnect an MQTT client
    question: How do I disconnect a rogue MQTT client from the broker?
  - id: getMqttClientConnection
    intent: Check an MQTT client's connection status
    question: Is a particular MQTT client still connected?
  - id: listMqttClientSubscriptions
    intent: List an MQTT client's subscriptions
    question: Which topics is a given MQTT client subscribed to?
  - id: invalidateMqttClientSession
    intent: Invalidate an MQTT client's session
    question: How do I clear a client's session without disconnecting it?
  phrasing_ops: 6
  slug: hivemq-mqtt-api
artifact_total: 18
asyncapis:
- description: AsyncAPI description of the message-oriented surface of a HiveMQ enterprise MQTT broker. HiveMQ implements MQTT 3.1, MQTT 3.1.1, and MQTT 5 over plain TCP, TLS, WebSocket, and Secure WebSocket listene
  name: HiveMQ MQTT Broker
  slug: hivemq-asyncapi
collections:
- collection_type: open
  name: HiveMQ REST Data Hub API
  slug: open-hivemq-data-hub-api
- collection_type: open
  name: HiveMQ REST Data Hub Management API
  slug: open-hivemq-management-api
- collection_type: open
  name: HiveMQ REST Data Hub Mqtt API
  slug: open-hivemq-mqtt-api
- collection_type: open
  name: HiveMQ REST API
  slug: open-hivemq
common:
- group: commercial
  href: https://artifacts.apis.io/hivemq/plans/hivemq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hivemq-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/hivemq/capabilities/hivemq-capability-edges.yml
  title: HiveMQ Business Capability Map
  type: CapabilityMap
  url: capabilities/hivemq-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hivemq/agentic-access/hivemq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hivemq-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hivemq/security/hivemq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hivemq-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hivemq/security/hivemq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hivemq-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hivemq/security/hivemq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hivemq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hivemq/authentication/hivemq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hivemq-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.hivemq.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hivemq.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hivemq.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.hivemq.com/signup
- group: other
  title: ''
  type: Cloud
  url: https://www.hivemq.com/cloud
- group: build
  title: ''
  type: GitHub
  url: https://github.com/hivemq
- group: operate
  title: ''
  type: Community Edition
  url: https://www.hivemq.com/developers/community
- group: company
  title: ''
  type: Blog
  url: https://www.hivemq.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hivemq
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.hivemq.com/llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.hivemq.com/developers/
- group: start
  title: ''
  type: SignUp
  url: https://console.hivemq.cloud/
- group: start
  title: ''
  type: Login
  url: https://console.hivemq.cloud/
- group: operate
  title: ''
  type: Support
  url: https://www.hivemq.com/company/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hivemq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hivemq.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hivemq.com/legal/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hivemq.cloud/
- group: auth
  title: ''
  type: Security
  url: https://www.hivemq.com/solutions/technology/hivemq-security/
- group: auth
  title: ''
  type: Compliance
  url: https://www.hivemq.com/solutions/technology/hivemq-security/
- group: build
  href: https://artifacts.apis.io/hivemq/packages/hivemq-packages.yml
  title: ''
  type: Packages
  url: packages/hivemq-packages.yml
- group: build
  href: https://artifacts.apis.io/hivemq/packages/hivemq-packages.yml
  title: ''
  type: SDKs
  url: packages/hivemq-packages.yml
- group: build
  href: https://artifacts.apis.io/hivemq/cli/hivemq-cli.yml
  title: ''
  type: CLI
  url: cli/hivemq-cli.yml
- group: design
  href: https://artifacts.apis.io/hivemq/lifecycle/hivemq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hivemq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hivemq/conformance/hivemq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hivemq-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hivemq/llms/hivemq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hivemq-llms.txt
- group: commercial
  href: https://artifacts.apis.io/hivemq/terms/hivemq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hivemq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hivemq/privacy/hivemq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hivemq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hivemq/compliance/hivemq-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hivemq-compliance.yml
- group: other
  href: https://artifacts.apis.io/hivemq/eligibility/hivemq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hivemq-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hivemq/ai-preferences/hivemq-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hivemq-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hivemq/data-license/hivemq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hivemq-data-license.yml
created: '2026-05-11'
description: HiveMQ is an enterprise MQTT broker and IoT connectivity platform that provides reliable, scalable bidirectional messaging between connected devices and back-end systems using the MQTT protocol. It supports MQTT 3, MQTT 5, MQTT over WebSocket, clustering, multi-cloud deployments, and an extensible enterprise extension framework for security, data routing, and stream processing through HiveMQ Data Hub. HiveMQ exposes a REST API (OpenAPI 3.0) for broker administration, client management, backups, trace recordings, and Data Hub policy management.
finops:
- has_sources: true
  method: derived
  name: HiveMQ Finops
  primary_unit: 1 broker deployment
  service_category: ''
  slug: hivemq-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hivemq.png
layout: provider
modified: '2026-08-08'
name: HiveMQ
nav: Providers
network: true
overview: 'HiveMQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including MQTT over WebSocket, Data Hub API, Management API, and 1 more. Tagged areas include MQTT, IoT, Messaging, Message Broker, and Pub/Sub.


  The HiveMQ catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  HiveMQ''s developer surface includes authentication, documentation, pricing, signup flow, GitHub presence, engineering blog, support, and 32 more developer resources.'
plans:
- name: HiveMQ Plans Pricing
  plan_count: 6
  slug: hivemq-plans-pricing
- name: HiveMQ Price Estimates
  plan_count: 0
  slug: hivemq-price-estimates
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 29
  extends:
  - spectral:asyncapi
  name: HiveMQ — asyncapi rules
  rule_count: 2
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 2
  slug: hivemq-asyncapi-spectral-rules
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.09
  coverage:
    artifact_dirs: 33
    catalog_earned: 50.8
    catalog_earned_first_party: 12.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 29.5
    contract_quality: 54.7
    developer_ergonomics: 53.5
    discoverability: 64.3
    operational_transparency: 33.3
  previous_composite: 59.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hivemq/hivemq-2026-07-25T221301.png
security:
- kind: authentication
  name: HiveMQ Authentication
  slug: hivemq-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: HiveMQ Domain Security
  slug: hivemq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HiveMQ Vulnerability Disclosure
  slug: hivemq-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: HiveMQ Trust Center
  slug: hivemq-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, CSA STAR
slug: hivemq
tags:
- MQTT
- IoT
- Messaging
- Message Broker
- Pub/Sub
- WebSocket
- Real-Time
website: https://www.hivemq.com
---
