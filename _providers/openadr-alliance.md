---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: OpenADR Alliance Agentic Access
  operation_count: 51
  slug: openadr-alliance-agentic-access
  summary_line: 51 operations · 22 acting
api_count: 4
apis:
- baseURL: http://localhost:8081/openadr3
  baseurl_source: spec
  description: The Auth API from OpenADR Alliance — 2 operation(s) for auth.
  name: OpenADR Alliance Auth API
  phrasing_intents:
  - id: fetchToken
    intent: Get an access token from headers
    question: How do I exchange a client ID and secret for an access token in a header request?
  - id: postAuthToken
    intent: Get an access token from a POST body
    question: Can I post client credentials and a grant type to get an OAuth2 access token?
  - id: getAuthServerInfo
    intent: Get the token endpoint URL
    question: Where is the token endpoint for the OpenADR authorization server?
  phrasing_ops: 3
  slug: openadr-alliance-auth-api
- baseURL: http://localhost:8081/openadr3
  baseurl_source: spec
  description: The events API from OpenADR Alliance — 2 operation(s) for events.
  name: OpenADR Alliance Events API
  phrasing_intents:
  - id: searchAllEvents
    intent: List all events
    question: What events are known to the OpenADR server?
  - id: createEvent
    intent: Create an OADR event
    question: How do I send an OADR notification event with an interval?
  - id: searchEventsByID
    intent: Get an event
    question: How do I fetch one event by its ID?
  - id: updateEvent
    intent: Update an event
    question: How do I change the intervals on an existing event?
  - id: deleteEvent
    intent: Delete an event
    question: How do I delete an event?
  phrasing_ops: 5
  slug: openadr-alliance-events-api
- baseURL: https://virtserver.swaggerhub.com/OPENADR3_1/openADR3.1.0/1.0.0
  baseurl_source: spec
  description: The MQTT_notifier API from OpenADR Alliance — 12 operation(s) for mqtt_notifier.
  name: OpenADR Alliance MQTT Notifier API
  phrasing_intents:
  - id: listAllMqttNotifierTopicsPrograms
    intent: List MQTT topics for program operations
    question: Which MQTT topics does the notifier use to publish program operations?
  - id: listAllMqttNotifierTopicsProgram
    intent: List MQTT topics for one program
    question: What MQTT topics does the notifier use for a specific program?
  - id: listAllMqttNotifierTopicsEvents
    intent: List MQTT topics for all events
    question: Which MQTT topics does the notifier use to publish events?
  - id: listAllMqttNotifierTopicsProgramEvents
    intent: List MQTT topics for events of one program
    question: What MQTT topics does the notifier use for events of a single program?
  - id: listAllMqttNotifierTopicsReports
    intent: List MQTT topics for all reports
    question: Which MQTT topics does the notifier use to publish reports?
  - id: listAllMqttNotifierTopicsSubscriptions
    intent: List MQTT topics for all subscriptions
    question: Which MQTT topics does the notifier use to publish subscriptions?
  - id: listAllMqttNotifierTopicsVens
    intent: List MQTT topics for all VENs
    question: Which MQTT topics does the notifier use to publish VEN operations?
  - id: listAllMqttNotifierTopicsVen
    intent: List MQTT topics for one VEN
    question: What MQTT topics does the notifier use for a specific VEN?
  phrasing_ops: 12
  slug: openadr-alliance-mqtt-notifier-api
- baseURL: https://virtserver.swaggerhub.com/OPENADR3_1/openADR3.1.0/1.0.0
  baseurl_source: spec
  description: The notifiers API from OpenADR Alliance — 1 operation(s) for notifiers.
  name: OpenADR Alliance Notifiers API
  phrasing_intents:
  - id: listAllNotifiers
    intent: List all notifier bindings
    question: Which notifier bindings does the OpenADR server support?
  phrasing_ops: 1
  slug: openadr-alliance-notifiers-api
- baseURL: http://localhost:8081/openadr3
  baseurl_source: spec
  description: The programs API from OpenADR Alliance — 2 operation(s) for programs.
  name: OpenADR Alliance Programs API
  phrasing_intents:
  - id: searchAllPrograms
    intent: List all programs
    question: Which demand response programs are available on the server?
  - id: createProgram
    intent: Create a program
    question: How do I add a new demand response program?
  - id: searchProgramByProgramId
    intent: Get a program
    question: What are the details of one program?
  - id: updateProgram
    intent: Update a program
    question: How do I change an existing program's details?
  - id: deleteProgram
    intent: Delete a program
    question: How do I remove a program?
  phrasing_ops: 5
  slug: openadr-alliance-programs-api
- baseURL: http://localhost:8081/openadr3
  baseurl_source: spec
  description: The reports API from OpenADR Alliance — 2 operation(s) for reports.
  name: OpenADR Alliance Reports API
  phrasing_intents:
  - id: searchAllReports
    intent: List all reports
    question: Which reports exist in the OpenADR server?
  - id: createReport
    intent: Add a report
    question: How do I submit a new report for an event?
  - id: searchReportsByReportID
    intent: Get a report by ID
    question: How do I fetch one report by its ID?
  - id: updateReport
    intent: Update a report
    question: How do I change an existing report?
  - id: deleteReport
    intent: Delete a report
    question: How do I delete a report?
  phrasing_ops: 5
  slug: openadr-alliance-reports-api
- baseURL: https://virtserver.swaggerhub.com/OPENADR3_1/openADR3.1.0/1.0.0
  baseurl_source: spec
  description: The resources API from OpenADR Alliance — 2 operation(s) for resources.
  name: OpenADR Alliance Resources API
  phrasing_intents:
  - id: searchVenResources
    intent: List a vendor's resources
    question: Which resources are registered to a vendor?
  - id: createResource
    intent: Create a resource
    question: How do I register a new resource with a vendor?
  - id: searchVenResourceByID
    intent: Get a vendor resource by ID
    question: What are the details of one resource a vendor registered?
  - id: updateVenResource
    intent: Update a vendor resource
    question: How do I change a resource a vendor already registered?
  - id: deleteVenResource
    intent: Delete a vendor resource
    question: How do I remove a resource a vendor registered?
  phrasing_ops: 5
  slug: openadr-alliance-resources-api
- baseURL: http://localhost:8081/openadr3
  baseurl_source: spec
  description: The subscriptions API from OpenADR Alliance — 2 operation(s) for subscriptions.
  name: OpenADR Alliance Subscriptions API
  phrasing_intents:
  - id: searchSubscriptions
    intent: List subscriptions
    question: Which VENs are subscribed to a program?
  - id: createSubscription
    intent: Subscribe a client to program objects
    question: How do I subscribe a VEN to notifications for a program?
  - id: searchSubscriptionByID
    intent: Get a subscription
    question: What objects and operations is a given subscription watching?
  - id: updateSubscription
    intent: Change a subscription's objects or operations
    question: Can I change which objects a subscription watches?
  - id: deleteSubscription
    intent: Delete a subscription
    question: How do I stop a subscription I no longer need?
  phrasing_ops: 5
  slug: openadr-alliance-subscriptions-api
- baseURL: http://localhost:8081/openadr3
  baseurl_source: spec
  description: The vens API from OpenADR Alliance — 4 operation(s) for vens.
  name: OpenADR Alliance Vens API
  phrasing_intents:
  - id: searchVens
    intent: List virtual energy nodes
    question: Which virtual energy nodes (VENs) are registered in the OpenADR system?
  - id: createVen
    intent: Register a virtual energy node
    question: How do I register a new VEN for demand response?
  - id: searchVenByID
    intent: Get a virtual energy node
    question: What name and attributes does a particular VEN have?
  - id: updateVen
    intent: Update a virtual energy node
    question: How do I rename an existing VEN or change its attributes?
  - id: deleteVen
    intent: Delete a virtual energy node
    question: How do I remove a VEN from the system?
  - id: searchVenResources
    intent: List resources of a VEN
    question: What devices or systems are attached to a VEN?
  - id: createResource
    intent: Add a resource to a VEN
    question: How do I add a device or system as a resource to a VEN?
  - id: searchVenResourceByID
    intent: Get a resource of a VEN
    question: What attributes does one resource of a VEN have?
  phrasing_ops: 10
  slug: openadr-alliance-vens-api
arazzos:
- description: 'BL/VTN-side flow against an OpenADR 3.1.1 VTN: authenticate with the client-credentials grant, create (or reuse) a program, publish an event carrying priced intervals against it, then read the event b'
  name: Publish a program and dispatch a demand response event
  slug: openadr-alliance-dispatch-event
- description: 'VEN-side onboarding against an OpenADR 3.1.1 VTN: authenticate, register the VEN, attach a controllable resource, ask the VTN which notifier bindings it supports, and register a webhook subscription f'
  name: Onboard a VEN, attach a resource, and subscribe to event notifications
  slug: openadr-alliance-ven-onboard-and-subscribe
artifact_total: 26
asyncapis:
- description: Event surface of the OpenADR 3 protocol, derived from the OpenADR 3.1.1 OpenAPI contract and the Alliance-published notifications design document. The OpenADR Alliance publishes no AsyncAPI document o
  name: OpenADR 3 Object Operation Notifications
  slug: openadr-alliance-notifications-asyncapi
- description: ''
  name: Openadr Alliance Webhooks
  slug: openadr-alliance-webhooks
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/openadr-alliance/overview
- group: other
  href: https://artifacts.apis.io/openadr-alliance/capabilities/openadr-alliance-capability-edges.yml
  title: OpenADR Alliance Business Capability Map
  type: CapabilityMap
  url: capabilities/openadr-alliance-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/grid-coordination/openadr3-specification/issues
- group: other
  href: https://artifacts.apis.io/openadr-alliance/overlays/openadr-alliance-openadr-3-1-1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/openadr-alliance-openadr-3-1-1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/openadr-alliance/overlays/openadr-alliance-openadr-3-1-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/openadr-alliance-openadr-3-1-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/openadr-alliance/overlays/openadr-alliance-openadr-3-0-1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/openadr-alliance-openadr-3-0-1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/openadr-alliance/overlays/openadr-alliance-openadr-3-0-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/openadr-alliance-openadr-3-0-0-overlay.yaml
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/grid-coordination/openadr3-specification/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/openadr-alliance/agentic-access/openadr-alliance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openadr-alliance-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openadr-alliance/security/openadr-alliance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openadr-alliance-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openadr-alliance/authentication/openadr-alliance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openadr-alliance-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openadr-alliance/scopes/openadr-alliance-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/openadr-alliance-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.openadr.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.openadr.org/specification
- group: start
  title: ''
  type: Portal
  url: https://www.openadr.org/specification-download
- group: design
  title: ''
  type: Conformance
  url: https://www.openadr.org/openadr-3-certification
- group: build
  title: ''
  type: Tools
  url: https://test-tool.openadr.org/
- group: other
  title: ''
  type: Directory
  url: https://products.openadr.org/
- group: other
  title: ''
  type: Directory
  url: https://ecoport.openadr.org/
- group: operate
  title: ''
  type: Support
  url: https://www.openadr.org/faq
- group: company
  title: ''
  type: Blog
  url: https://www.openadr.org/openadr-alliance-blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oadr3-org
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openadr-alliance
- group: start
  title: ''
  type: Login
  url: https://www.openadr.org/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openadr.org/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.openadr.org/contact-us
- group: build
  href: https://artifacts.apis.io/openadr-alliance/packages/openadr-alliance-packages.yml
  title: Client library inventory (all third-party)
  type: Packages
  url: packages/openadr-alliance-packages.yml
- group: agent
  href: https://artifacts.apis.io/openadr-alliance/llms/openadr-alliance-llms.txt
  title: llms.txt for the OpenADR Alliance
  type: LLMsTxt
  url: llms/openadr-alliance-llms.txt
- group: design
  href: https://artifacts.apis.io/openadr-alliance/conformance/openadr-alliance-conformance.yml
  title: Standards conformance assessment
  type: Conformance
  url: conformance/openadr-alliance-conformance.yml
- group: design
  href: https://artifacts.apis.io/openadr-alliance/lifecycle/openadr-alliance-lifecycle.yml
  title: Specification and certification lifecycle
  type: Lifecycle
  url: lifecycle/openadr-alliance-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openadr-alliance/conventions/openadr-alliance-conventions.yml
  title: OpenADR 3 cross-cutting conventions
  type: Conventions
  url: conventions/openadr-alliance-conventions.yml
- group: operate
  href: https://artifacts.apis.io/openadr-alliance/changelog/openadr-alliance-changelog.yml
  title: OpenADR 3 specification change log
  type: ChangeLog
  url: changelog/openadr-alliance-changelog.yml
- group: start
  href: https://artifacts.apis.io/openadr-alliance/sandbox/openadr-alliance-sandbox.yml
  title: Test tool, test assets and test certificates
  type: Sandbox
  url: sandbox/openadr-alliance-sandbox.yml
- group: design
  href: https://artifacts.apis.io/openadr-alliance/vocabulary/openadr-alliance-vocabulary.yml
  title: OpenADR 3 controlled vocabulary
  type: Vocabulary
  url: vocabulary/openadr-alliance-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openadr-alliance/skills/_index.yml
  title: Packaged Agent Skills for OpenADR 3
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openadr-alliance/arazzo/openadr-alliance-dispatch-event.yml
  title: Publish a program and dispatch a demand response event
  type: Arazzo
  url: arazzo/openadr-alliance-dispatch-event.yml
- group: design
  href: https://artifacts.apis.io/openadr-alliance/arazzo/openadr-alliance-ven-onboard-and-subscribe.yml
  title: Onboard a VEN, attach a resource, and subscribe
  type: Arazzo
  url: arazzo/openadr-alliance-ven-onboard-and-subscribe.yml
- group: commercial
  href: https://artifacts.apis.io/openadr-alliance/plans/openadr-alliance-plans.yml
  title: Membership dues, test tool and consulting pricing
  type: Plans
  url: plans/openadr-alliance-plans.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.openadr.org/specification-download
- group: docs
  title: ''
  type: APIReference
  url: https://www.openadr.org/specification
- group: start
  title: ''
  type: GettingStarted
  url: https://www.openadr.org/how-to-build-a-product
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openadr.org/join
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openadr.org/openadr-test-tool-store
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openadr.org/assets/docs/OpenADR%20Alliance%20Bylaws%20%26%20Member%20Agreement.zip
- group: start
  title: ''
  type: SignUp
  url: https://www.openadr.org/join
- group: build
  title: ''
  type: Tools
  url: https://www.openadr.org/openadr-test-tool-store
- group: learn
  title: ''
  type: Training
  url: https://www.openadr.org/openadr-training
- group: other
  title: ''
  type: CaseStudies
  url: https://www.openadr.org/case-studies
- group: operate
  title: ''
  type: PressReleases
  url: https://www.openadr.org/press-releases
- group: other
  title: ''
  type: Events
  url: https://www.openadr.org/event-conference-calendar
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/grid-coordination/openadr3-specification
- group: other
  href: https://artifacts.apis.io/openadr-alliance/well-known/openadr-alliance-well-known.yml
  title: .well-known probe results (no discovery documents found)
  type: Probe
  url: well-known/openadr-alliance-well-known.yml
- group: other
  href: https://artifacts.apis.io/openadr-alliance/privacy/openadr-alliance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openadr-alliance-privacy-policy.yml
created: '2026-07-27'
description: 'The OpenADR Alliance is a San Ramon, California mutual-benefit membership corporation that develops, certifies, and promotes OpenADR, the open information-exchange model utilities, ISOs/RTOs, aggregators, and device makers use to automate demand response and dispatch distributed energy resources. It is a standards body, not a service operator: it publishes the OpenADR 2.0a/2.0b profile specifications (approved by the IEC as IEC/PAS 62746-10-1) and OpenADR 3.0/3.1, which abandoned the SOAP-era design and is now defined entirely by an OpenAPI 3.0 contract covering programs, events, reports, subscriptions, VENs, and resources, secured with OAuth 2.0 client credentials. It also runs the OpenADR and EcoPort (CTA-2045-B) certification programmes and their public certified-product databases. Its API posture is honest but narrow: the OpenADR 3 OpenAPI is a genuine, parseable machine-readable contract, and the specifications are license-free, but the Alliance itself operates no developer
  portal, no api./developer./docs. subdomain, and no hosted API — its canonical specification repository (github.com/oadr3-org) has zero public repositories and requires membership, and the public route to the spec is a registration form that emails download links under terms and conditions. It publishes no consumer energy data and no open grid or market data; it defines the protocol that other parties implement. Home market is the United States, with adoption across Europe, Japan, Korea, and Australia.'
finops:
- has_sources: true
  method: derived
  name: OpenADR Alliance Finops
  primary_unit: membership
  service_category: ''
  slug: openadr-alliance-finops
  template: false
image: https://www.openadr.org/assets/site/openadrlogo347x75.png
layout: provider
modified: '2026-07-27'
name: OpenADR Alliance
nav: Providers
network: true
overview: 'OpenADR Alliance publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Auth API, Events API, MQTT Notifier API, and 6 more. Tagged areas include Energy, United States, Utilities, Electricity, and Demand Response.


  The OpenADR Alliance catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  OpenADR Alliance''s developer surface includes authentication, documentation, developer portal, tooling, support, engineering blog, changelog, and 46 more developer resources.'
plans:
- name: OpenADR Alliance Plans
  plan_count: 6
  slug: openadr-alliance-plans
- name: OpenADR Alliance Price Estimates
  plan_count: 0
  slug: openadr-alliance-price-estimates
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: OpenADR Alliance API Rules
  rule_count: 61
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 10
  slug: openadr-alliance-rules
scopes:
- name: OpenADR Alliance Scopes
  scope_count: 9
  slug: openadr-alliance-scopes
  summary_line: 9 scopes · clientCredentials
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 13.2
      score: 23.6
      weight: 0.15
    - against: base
      contribution: -5.93
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.25
  coverage:
    artifact_dirs: 38
    catalog_earned: 61.8
    catalog_earned_first_party: 18.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 68.1
    developer_ergonomics: 68.7
    discoverability: 64.3
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  open_source:
    applies: true
    score: 0.0
  previous_composite: 54.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openadr-alliance/openadr-alliance-2026-08-07T190522.png
security:
- kind: authentication
  name: OpenADR Alliance Authentication
  slug: openadr-alliance-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: OpenADR Alliance Domain Security
  slug: openadr-alliance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Authenticate against an OpenADR 3 VTN
  slug: openadr-alliance-authenticate
  url: https://artifacts.apis.io/openadr-alliance/skills/openadr-alliance-authenticate.md
- name: Publish a program and dispatch a demand response event
  slug: openadr-alliance-dispatch-a-demand-response-event
  url: https://artifacts.apis.io/openadr-alliance/skills/openadr-alliance-dispatch-a-demand-response-event.md
- name: Register a VEN and its resources
  slug: openadr-alliance-register-ven-and-resources
  url: https://artifacts.apis.io/openadr-alliance/skills/openadr-alliance-register-ven-and-resources.md
- name: Report telemetry back to a VTN
  slug: openadr-alliance-report-telemetry
  url: https://artifacts.apis.io/openadr-alliance/skills/openadr-alliance-report-telemetry.md
- name: Subscribe to VTN notifications over webhook or MQTT
  slug: openadr-alliance-subscribe-to-notifications
  url: https://artifacts.apis.io/openadr-alliance/skills/openadr-alliance-subscribe-to-notifications.md
slug: openadr-alliance
tags:
- Energy
- United States
- Utilities
- Electricity
- Demand Response
- Grid
- DER
- OpenADR
- Standards
- Smart Grid
- EV Charging
- Certification
- Real-Time
website: https://www.openadr.org/
---
