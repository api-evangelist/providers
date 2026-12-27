---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Esendex Agentic Access
  operation_count: 16
  slug: esendex-agentic-access
  summary_line: 16 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.esendex.com
  baseurl_source: declared
  description: The Credential Management API from Esendex — 6 operation(s) for credential management.
  name: Esendex Credential Management API
  phrasing_intents:
  - id: TitanAPIAuthServiceEmulationFrameworkCredentialManagementUseCasesUpdateCredentialUpdateCredentialEndpoint
    intent: Upgrade a credential
    question: How do I set a credential to upgrade on a certain date?
  - id: TitanAPIAuthServiceEmulationFrameworkCredentialManagementUseCasesGetCredentialsSingleGetCredentialEndpoint
    intent: Get one credential
    question: How do I look up a single credential by ID?
  - id: TitanAPIAuthServiceEmulationFrameworkCredentialManagementUseCasesDeleteCredentialDeleteCredentialEndpoint
    intent: Delete a credential
    question: How do I delete a credential?
  - id: TitanAPIAuthServiceEmulationFrameworkCredentialManagementUseCasesGetSessionsGetSessionsEndpoint
    intent: List a credential's sessions
    question: Which sessions are open for a credential?
  - id: TitanAPIAuthServiceEmulationFrameworkCredentialManagementUseCasesDeleteSessionsDeleteSessionsEndpoint
    intent: Close all sessions for a credential
    question: How do I close every session for a credential?
  - id: TitanAPIAuthServiceEmulationFrameworkCredentialManagementUseCasesCreateSessionsCreateSessionsEndpoint
    intent: Create sessions for a credential
    question: How do I open new sessions for a credential?
  - id: TitanAPIAuthServiceEmulationFrameworkCredentialManagementUseCasesGetCredentialsManyGetCredentialsEndpoint
    intent: List credentials
    question: Which credentials exist for a user?
  - id: TitanAPIAuthServiceEmulationFrameworkCredentialManagementUseCasesCreateCredentialCreateCredentialEndpoint
    intent: Create a credential
    question: How do I create a credential for a user?
  phrasing_ops: 11
  slug: esendex-credential-management-api
- baseURL: https://api.esendex.com
  baseurl_source: declared
  description: The Message Dispatcher API from Esendex — 2 operation(s) for message dispatcher.
  name: Esendex Message Dispatcher API
  phrasing_intents:
  - id: TitanCustomerUpgradesEmulationEsendexUseCasesSendMessageApiEsendexSendMessageV10Endpoint
    intent: Send a message via v1.0
    question: How do I send a text message through the v1.0 message dispatcher?
  - id: TitanCustomerUpgradesEmulationEsendexUseCasesSendMessageApiEsendexSendMessageV11Endpoint
    intent: Send a message via v1.1
    question: Can I send a message through the v1.1 dispatcher with retries?
  phrasing_ops: 2
  slug: esendex-message-dispatcher-api
- baseURL: https://api.esendex.com
  baseurl_source: declared
  description: The Message Headers API from Esendex — 3 operation(s) for message headers.
  name: Esendex Message Headers API
  phrasing_intents:
  - id: TitanCustomerUpgradesEmulationEsendexUseCasesGetMessageBodyApiEsendexGetMessageBodyEndpoint
    intent: Get the body of a message header
    question: How do I read the body of a message header in the emulation API?
  - id: TitanCustomerUpgradesEmulationEsendexUseCasesGetMessageApiEsendexGetMessageEndpoint
    intent: Get a message header
    question: How do I look up a message header by ID in the emulation API?
  - id: TitanCustomerUpgradesEmulationEsendexUseCasesGetAllMessagesApiEsendexGetAllMessagesEndpoint
    intent: List message headers
    question: How do I list message headers in the emulation API?
  phrasing_ops: 3
  slug: esendex-message-headers-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/esendex/capabilities/esendex-capability-edges.yml
  title: Esendex Business Capability Map
  type: CapabilityMap
  url: capabilities/esendex-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/esendex/agentic-access/esendex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/esendex-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/esendex/rules/esendex-rules.yml
  title: ''
  type: Spectral
  url: rules/esendex-rules.yml
- group: design
  href: https://artifacts.apis.io/esendex/json-ld/esendex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/esendex-context.jsonld
- group: design
  href: https://artifacts.apis.io/esendex/vocabulary/esendex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/esendex-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/esendex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/esendex/data-model/esendex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/esendex-data-model.yml
- group: design
  href: https://artifacts.apis.io/esendex/errors/esendex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/esendex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/esendex/conformance/esendex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/esendex-conformance.yml
- group: other
  href: https://artifacts.apis.io/esendex/hosts/esendex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esendex-hosts.yml
- group: other
  href: https://artifacts.apis.io/esendex/vendors/esendex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/esendex-vendors.yml
- group: build
  href: https://artifacts.apis.io/esendex/packages/esendex-packages.yml
  title: ''
  type: SDKs
  url: packages/esendex-packages.yml
- group: build
  href: https://artifacts.apis.io/esendex/packages/esendex-packages.yml
  title: ''
  type: Packages
  url: packages/esendex-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.esendex.com/
- group: auth
  href: https://artifacts.apis.io/esendex/authentication/esendex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/esendex-authentication.yml
- group: auth
  href: https://artifacts.apis.io/esendex/security/esendex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esendex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.esendex.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.esendex.co.uk/developers/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.esendex.co.uk/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://www.esendex.co.uk/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.esendex.co.uk/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.esendex.co.uk/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.esendex.co.uk/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.esendex.co.uk/blog/
created: '2026-10-13'
description: Esendex provides global business SMS and multichannel messaging services, offering APIs for SMS, WhatsApp, RCS, Email, Voice and more. It serves enterprises across multiple countries, enabling messaging, notifications, two‑factor authentication, digital letters and chatbot integration through a unified platform.
json_schemas:
- name: ApiResponseOfCreateCredentialResponse
  property_count: 2
  slug: esendex-api-response-of-create-credential-response
- name: ApiResponseOfGetCredentialsResponse
  property_count: 2
  slug: esendex-api-response-of-get-credentials-response
- name: ApiResponseOfGetSessionsResponse
  property_count: 2
  slug: esendex-api-response-of-get-sessions-response
- name: ApiResponseOfUserCredential
  property_count: 2
  slug: esendex-api-response-of-user-credential
- name: CreateCredentialRequest
  property_count: 8
  slug: esendex-create-credential-request
- name: messages
  property_count: 9
  slug: esendex-messages
jsonld:
- class_count: 14
  name: Esendex Context
  property_count: 27
  slug: esendex-context
layout: provider
modified: '2026-10-13'
name: Esendex
nav: Providers
network: true
overview: 'Esendex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Credential Management API, Message Dispatcher API, and Message Headers API. Tagged areas include SMS, Messaging, Communications, and Business.


  The Esendex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Esendex''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, engineering blog, and 17 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Esendex API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: esendex-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 20.4
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.58
  coverage:
    artifact_dirs: 24
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 64.5
    discoverability: 53.6
    operational_transparency: 14.3
  previous_composite: 38.6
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
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/esendex/esendex-2026-11-03T131615.png
security:
- kind: authentication
  name: Esendex Authentication
  slug: esendex-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Esendex Domain Security
  slug: esendex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: esendex-send-message
  slug: esendex-send-message
  url: https://artifacts.apis.io/esendex/skills/esendex-send-message.md
slug: esendex
tags:
- SMS
- Messaging
- Communications
- Business
website: https://www.esendex.com
---
