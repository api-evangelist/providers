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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: GBG Agentic Access
  operation_count: 39
  slug: gbg-agentic-access
  summary_line: 39 operations · 23 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: GBG's ID3global identity verification SOAP web service (WCF), served from id3global.com (site titled "GBG | ID3global", copyright GB Group plc), with 179 operations; a pilot environment is at pilot.id
  name: GBG ID3global
  slug: gbg-id3global
- baseURL: https://eu.platform.go.gbgplc.com/captain/api
  baseurl_source: contract
  description: The As API from GBG — 1 operation(s) for as.
  name: GBG As API
  phrasing_intents:
  - id: postAsTokenOauth2
    intent: Get an access token for API authentication
    question: How do I get an access token to call the GO API?
  phrasing_ops: 1
  slug: gbg-as-api
- baseURL: https://eu.platform.go.gbgplc.com/v2/captain
  baseurl_source: declared
  description: The Authentication API from GBG — 1 operation(s) for authentication.
  name: GBG Authentication API
  phrasing_intents:
  - id: postAsTokenOauth2
    intent: Get an access token for API authentication
    question: How do I get an access token to call the GBG API?
  phrasing_ops: 1
  slug: gbg-authentication-api
- baseURL: https://eu.platform.go.gbgplc.com/v2/captain
  baseurl_source: declared
  description: The Customer APIs API from GBG — 6 operation(s) for customer apis.
  name: GBG Customer APIs API
  phrasing_intents:
  - id: startJourney
    intent: Start a journey
    question: How do I kick off a new customer journey?
  - id: addDevice
    intent: Start a device connection
    question: How do I connect a device to a journey instance?
  - id: getJourneyState
    intent: Get a journey's state
    question: What state is a journey instance in right now?
  - id: getTaskSchema
    intent: Get a task's schema
    question: What does a single task in a journey ask for?
  - id: getTasksSchema
    intent: Get the schema for all journey tasks
    question: What tasks are assigned to an end user in a journey?
  - id: deleteInstance
    intent: Delete a journey instance
    question: How do I delete a journey instance?
  phrasing_ops: 6
  slug: gbg-customer-apis-api
- baseURL: https://eu.platform.go.gbgplc.com/v2/captain
  baseurl_source: declared
  description: The Device API from GBG — 4 operation(s) for device.
  name: GBG Device API
  phrasing_intents:
  - id: postJourneyDeviceStart
    intent: Generate a device onboarding connect token
    question: How does a device get a one-time token to start onboarding?
  - id: postJourneyDeviceConnect
    intent: Complete the device-onboarding handshake
    question: How does a new device finish the onboarding handshake with Journey?
  - id: postJourneyDeviceRefresh
    intent: Renew a device session
    question: Can I extend the session of a device that is already onboarded?
  - id: postJourneyDeviceValidate
    intent: Validate an end-user JWT for a device
    question: How do I validate an end-user session JWT on a device?
  phrasing_ops: 4
  slug: gbg-device-api
- baseURL: https://eu.platform.go.gbgplc.com/v2/captain
  baseurl_source: declared
  description: The End User APIs API from GBG — 3 operation(s) for end user apis.
  name: GBG End User APIs API
  phrasing_intents:
  - id: deviceConnect
    intent: Connect or refresh an end user's device
    question: How does an end user connect their device to a journey?
  - id: getTasks
    intent: List tasks assigned to an end user
    question: What tasks does the end user need to complete in their journey?
  - id: updateTask
    intent: Submit end user data for a task
    question: How does an end user submit data for a task in a journey?
  phrasing_ops: 3
  slug: gbg-end-user-apis-api
- baseURL: https://eu.platform.go.gbgplc.com/v2/captain
  baseurl_source: declared
  description: The Health API from GBG — 1 operation(s) for health.
  name: GBG Health API
  phrasing_intents:
  - id: health
    intent: Check the flow captain health status
    question: Is the flow captain up and responding?
  phrasing_ops: 1
  slug: gbg-health-api
- baseURL: https://eu.platform.go.gbgplc.com/v2/captain
  baseurl_source: declared
  description: The Interaction API from GBG — 6 operation(s) for interaction.
  name: GBG Interaction API
  phrasing_intents:
  - id: postJourneyInteractionFetch
    intent: Get the current interaction state of a journey
    question: What is the participant's current interaction state in a journey?
  - id: postJourneyInteractionSubmit
    intent: Submit participant data for a journey interaction
    question: How do I submit the participant's answers to a journey interaction?
  - id: postJourneyInteractionAssetUpload
    intent: Stream an asset to storage for a journey interaction
    question: How do I upload an encrypted selfie or document image for a journey?
  - id: postJourneyInstanceByInstanceIdHandoffToken
    intent: Mint a handoff token for a journey instance
    question: How can a second device join a journey that already started?
  - id: postJourneyLoqateSearch
    intent: Search addresses for a journey
    question: How do I suggest addresses for a journey participant's home address?
  - id: postJourneyLoqateRetrieve
    intent: Retrieve full address details for a journey
    question: How do I get the full address details from a Loqate address ID in a journey?
  phrasing_ops: 6
  slug: gbg-interaction-api
- baseURL: https://eu.platform.go.gbgplc.com/v2/captain
  baseurl_source: declared
  description: The Interaction Service API from GBG — 2 operation(s) for interaction service.
  name: GBG Interaction Service API
  phrasing_intents:
  - id: submitInteraction
    intent: Submit an interaction in a journey
    question: How do I record a participant's interaction with a journey?
  - id: fetchInteraction
    intent: Start a GO Next Gen Flow journey
    question: How do I start a GO Next Gen Flow journey and get its interaction details?
  phrasing_ops: 2
  slug: gbg-interaction-service-api
- baseURL: https://eu.platform.go.gbgplc.com/v2/captain
  baseurl_source: declared
  description: The Journey API from GBG — 9 operation(s) for journey.
  name: GBG Journey API
  phrasing_intents:
  - id: postJourneyStart
    intent: Start a journey from a delivery
    question: How do I start a customer journey from a delivery definition?
  - id: postJourneyStateFetch
    intent: Get a journey instance's state
    question: How do I check which step a journey instance is at?
  - id: postJourneySchemaFetch
    intent: Get JSON schemas for a journey's interactions
    question: What fields does a journey expect a user to fill in?
  - id: postJourneyTaskSchema
    intent: Get the active task schema (V1 shim)
    question: What does the active interaction of a journey task expect?
  - id: postJourneyTerminate
    intent: End an active journey
    question: How do I end a customer's journey early?
  - id: postJourneyStateDelete
    intent: Permanently delete a completed journey
    question: How do I permanently remove a completed journey's state?
  - id: postJourneyTaskList
    intent: List a customer's journey tasks
    question: Which tasks are assigned to a customer in their journey?
  - id: postJourneyTaskListSchema
    intent: List journey tasks with their schemas
    question: What tasks are active in a journey and what do they expect?
  phrasing_ops: 9
  slug: gbg-journey-api
- baseURL: https://eu.platform.go.gbgplc.com/v2/captain
  baseurl_source: declared
  description: The Journey execution API from GBG — 1 operation(s) for journey execution.
  name: GBG Journey execution API
  phrasing_intents:
  - id: postAsTokenOauth2
    intent: Get an access token for the API
    question: How do I authenticate API requests with my client ID and secret?
  phrasing_ops: 1
  slug: gbg-journey-execution-api
- baseURL: https://eu.platform.go.gbgplc.com/v2/captain
  baseurl_source: declared
  description: The Sandbox API from GBG — 2 operation(s) for sandbox.
  name: GBG Sandbox API
  slug: gbg-sandbox-api
artifact_total: 34
common:
- group: other
  href: https://artifacts.apis.io/gbg/capabilities/gbg-capability-edges.yml
  title: GBG Business Capability Map
  type: CapabilityMap
  url: capabilities/gbg-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gbg/agentic-access/gbg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gbg-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gbg/rules/gbg-rules.yml
  title: ''
  type: Spectral
  url: rules/gbg-rules.yml
- group: design
  href: https://artifacts.apis.io/gbg/json-ld/gbg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gbg-context.jsonld
- group: design
  href: https://artifacts.apis.io/gbg/vocabulary/gbg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gbg-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gbg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gbg/data-model/gbg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gbg-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gbg/changelog/gbg-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gbg-changelog.yml
- group: design
  href: https://artifacts.apis.io/gbg/lifecycle/gbg-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gbg-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gbg/errors/gbg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gbg-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gbg/conformance/gbg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gbg-conformance.yml
- group: other
  href: https://artifacts.apis.io/gbg/overlays/gbg-go-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gbg-go-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gbg/llms/gbg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gbg-llms.txt
- group: other
  href: https://artifacts.apis.io/gbg/a2a/gbg-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gbg-a2a.yml
- group: build
  href: https://artifacts.apis.io/gbg/mcp/gbg-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gbg-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gbg/mcp/gbg-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gbg-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gbg/well-known/gbg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gbg-well-known.yml
- group: other
  href: https://artifacts.apis.io/gbg/hosts/gbg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gbg-hosts.yml
- group: other
  href: https://artifacts.apis.io/gbg/vendors/gbg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gbg-vendors.yml
- group: build
  href: https://artifacts.apis.io/gbg/packages/gbg-packages.yml
  title: ''
  type: SDKs
  url: packages/gbg-packages.yml
- group: build
  href: https://artifacts.apis.io/gbg/packages/gbg-packages.yml
  title: ''
  type: Packages
  url: packages/gbg-packages.yml
- group: auth
  href: https://artifacts.apis.io/gbg/authentication/gbg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gbg-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gbg/security/gbg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gbg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gbgplc.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.go.gbgplc.com/docs/go-v2/homepage
- group: docs
  title: ''
  type: Documentation
  url: https://docs.go.gbgplc.com/docs/go-v2/homepage
- group: docs
  title: ''
  type: APIReference
  url: https://docs.go.gbgplc.com/docs/go-v2/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.go.gbgplc.com/docs/go-v2/get-started/quickstart/quickstartdev
- group: operate
  title: ''
  type: Support
  url: https://docs.go.gbgplc.com/docs/go-v2/get-started/troubleshooting-and-support
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.go.gbgplc.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.gbg.com/en/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GBGPLC
- group: operate
  title: ''
  type: Contact
  url: https://www.gbgplc.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gbgplc.com/legal-and-regulatory/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gbgplc.com/legal-and-regulatory/privacy-policy/
- group: other
  href: https://artifacts.apis.io/gbg/privacy/gbg-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gbg-privacy-policy.yml
created: '2026-10-18'
description: GBG (gbgplc.com, which also runs investor relations pages) is an identity verification, location intelligence and fraud prevention company. Its site describes solutions that help organisations quickly validate and verify the identity and location of their customers. Developers integrate through the GBG GO identity verification platform, whose documented REST API covers access tokens, starting customer journeys, retrieving and submitting tasks, and fetching journey state.
image: https://www.gbgplc.com/media/fj1baavn/facebook-profile-picture.png
json_schemas:
- name: ClientCredentialsGrantRequest
  property_count: 4
  slug: gbg-client-credentials-grant-request
- name: CreateSandboxScenarioRequest
  property_count: 2
  slug: gbg-create-sandbox-scenario-request
- name: DeleteResponse
  property_count: 3
  slug: gbg-delete-response
- name: DeviceConnectResponse
  property_count: 7
  slug: gbg-device-connect-response
- name: DeviceRefreshResponse
  property_count: 7
  slug: gbg-device-refresh-response
- name: DeviceStartResponse
  property_count: 4
  slug: gbg-device-start-response
- name: DeviceValidateResponse
  property_count: 5
  slug: gbg-device-validate-response
- name: InteractionFetchResponse
  property_count: 11
  slug: gbg-interaction-fetch-response
- name: JourneyStartResponse
  property_count: 5
  slug: gbg-journey-start-response
- name: PasswordGrantRequest
  property_count: 5
  slug: gbg-password-grant-request
- name: SchemaFetchResponse
  property_count: 3
  slug: gbg-schema-fetch-response
- name: SlimInteractionFetchResponse
  property_count: 10
  slug: gbg-slim-interaction-fetch-response
- name: SlimStateFetchResponse
  property_count: 5
  slug: gbg-slim-state-fetch-response
- name: StateFetchResponse
  property_count: 4
  slug: gbg-state-fetch-response
- name: TerminateResponse
  property_count: 1
  slug: gbg-terminate-response
- name: UpdateSandboxScenarioRequest
  property_count: 1
  slug: gbg-update-sandbox-scenario-request
jsonld:
- class_count: 33
  name: Gbg Context
  property_count: 86
  slug: gbg-context
layout: provider
mcp_servers:
- description: 'GBG publishes a remote MCP server for the GBG Go documentation (Mintlify-hosted docs site). It lets MCP clients search the docs and read page/OpenAPI content. It is a DOCUMENTATION server: it does not'
  name: GBG Go Documentation MCP Server
  slug: gbg-go-documentation-mcp-server
modified: '2026-10-18'
name: GBG
nav: Providers
network: true
overview: 'GBG publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including As API, Authentication API, Customer APIs API, and 9 more. Tagged areas include Company, Identity Verification, Fraud Prevention, KYC, and Location Intelligence.


  The GBG catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GBG''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 29 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: GBG API Rules
  rule_count: 13
  severity_counts:
    error: 8
    hint: 0
    info: 3
    warn: 2
  slug: gbg-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.79
  coverage:
    artifact_dirs: 35
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 73.2
    developer_ergonomics: 69.8
    discoverability: 80.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 27.3
      total: 11
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gbg/gbg-2026-11-03T132527.png
security:
- kind: authentication
  name: GBG Authentication
  slug: gbg-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GBG Domain Security
  slug: gbg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gbg
tags:
- Company
- Identity Verification
- Fraud Prevention
- KYC
- Location Intelligence
- Compliance
- Digital Identity
website: https://gbgplc.com
---
