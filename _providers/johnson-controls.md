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
    cli: quarter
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Johnson Controls Agentic Access
  operation_count: 70
  slug: johnson-controls-agentic-access
  summary_line: 70 operations · 16 acting
api_count: 1
apis:
- baseURL: https://{hostname}/api/v6
  baseurl_source: declared
  description: 'This section describes the operations you can perform on activities. Activities are a superset of all alarms and audits in a Metasys system. Use activities operations to view audits and alarms. Apply '
  name: Johnson Controls Activities API
  phrasing_intents:
  - id: getActivities
    intent: List audit and alarm activities
    question: Which alarms and audit activities have been generated in a building?
  - id: postActivitiesBatch
    intent: Run several audit or alarm operations at once
    question: Can I edit an audit and add an annotation in one request?
  - id: deleteActivitiesSubscription
    intent: Delete an activity stream subscription
    question: How do I stop receiving activity stream events?
  phrasing_ops: 3
  slug: johnson-controls-activities-api
- baseURL: https://{hostname}/api/v6
  baseurl_source: declared
  description: Alarms alert users to potential problems identified by a Metasys system, for example high zone temperatures. Use alarms operations to get object alarms, network device alarms, single alarms, alarm col
  name: Johnson Controls Alarms API
  phrasing_intents:
  - id: getObjectAlarms
    intent: List alarms for a building object
    question: What alarms are active on a specific building object?
  - id: getNetworkDeviceAlarms
    intent: List alarms for a network device
    question: Which alarms are raised on a network device?
  - id: getAlarm
    intent: Get one alarm
    question: What is the status of a specific alarm?
  - id: patchAlarm
    intent: Acknowledge or discard an alarm
    question: How do I acknowledge an alarm I've seen?
  - id: getAlarmAnnotations
    intent: List annotations on an alarm
    question: What notes have been added to an alarm?
  phrasing_ops: 5
  slug: johnson-controls-alarms-api
- baseURL: https://{hostname}/api/v6
  baseurl_source: declared
  description: 'How to retrieve, discard, and annotate audits. ### Relationships Audits have relationships to other resources in the system. Find information about the most important below. - **objects** When users o'
  name: Johnson Controls Audits API
  phrasing_intents:
  - id: getObjectAudits
    intent: List audits for a device or object
    question: Who changed a device's settings, and when?
  - id: getAudit
    intent: Get one audit
    question: What exactly happened in a specific audit?
  - id: patchAudit
    intent: Discard an audit
    question: How do I hide an audit I recorded by mistake?
  - id: getAuditAnnotations
    intent: List annotations on an audit
    question: What notes have been added to an audit?
  - id: postAuditAnnotation
    intent: Add a note to an audit
    question: How do I add a note to an audit?
  - id: getAuditsUsers
    intent: List users who appear in audits
    question: Which usernames show up in the audit trail?
  phrasing_ops: 6
  slug: johnson-controls-audits-api
- baseURL: https://{hostname}/api/v6
  baseurl_source: declared
  description: Operations to get and refresh an access token.
  name: Johnson Controls Authentication API
  phrasing_intents:
  - id: createToken
    intent: Request an access token
    question: How do I get an access token to call the Metasys API?
  - id: getToken
    intent: Refresh an expired access token
    question: How do I get a new token before my current one expires?
  phrasing_ops: 2
  slug: johnson-controls-authentication-api
- baseURL: https://{hostname}/api/v6
  baseurl_source: declared
  description: This section describes the operations you can perform on equipment. Equipment is a broad term for anything that makes a building run, including boilers, chillers, air handling units, lights, meters, a
  name: Johnson Controls Equipment API
  phrasing_intents:
  - id: getEquipmentHostedByDevice
    intent: List equipment hosted by a network device
    question: Which equipment instances does a network device host?
  - id: getEquipment
    intent: List equipment (deprecated)
    question: Is the old equipment list still supported?
  - id: getEquipmentInstance
    intent: Get an equipment instance
    question: What are the details of one equipment instance?
  - id: getServedByEquipment
    intent: List equipment served by equipment (deprecated)
    question: Is the old served-by-equipment call still available?
  - id: getUpstreamEquipment
    intent: List upstream equipment serving a device
    question: What equipment feeds a given piece of equipment?
  - id: getEquipmentPoints
    intent: List points defined on equipment
    question: Which points are defined on a piece of equipment?
  - id: getEquipmentTree
    intent: Get the equipment tree to a depth
    question: Can I get the whole equipment tree from the root?
  - id: getEquipmentSubtree
    intent: Get a subtree of the equipment tree
    question: Can I get just the equipment under one folder?
  phrasing_ops: 11
  slug: johnson-controls-equipment-api
- baseURL: https://{hostname}/api/v6
  baseurl_source: declared
  description: 'This section describes the operations you can perform on network devices. Network devices are physical devices such as coordinators and routers that are required for communication between hardware on '
  name: Johnson Controls network devices API
  phrasing_intents:
  - id: getNetworkDevices
    intent: List network devices
    question: Which network devices are on my site?
  - id: getNetworkDevice
    intent: Get a network device
    question: What type and status does a specific network device have?
  - id: deleteNetworkDevice
    intent: Delete a network device
    question: Can I delete a network device that is still online?
  - id: getChildNetworkDevices
    intent: List children of a network device
    question: What network devices sit under a given network device?
  - id: getNetworkDevicesHostingEquipment
    intent: List network devices hosting equipment
    question: Which network devices host a particular piece of equipment?
  - id: getNetworkDevicesServingSpace
    intent: List network devices serving a space
    question: Which network devices serve a given space?
  phrasing_ops: 6
  slug: johnson-controls-network-devices-api
- baseURL: https://{hostname}/api/v6
  baseurl_source: declared
  description: 'This section describes the operations you can perform on objects. Objects are self-contained functional items in the Metasys system, for a full definition refer to the [Metasys System Glossary](https:'
  name: Johnson Controls Objects API
  phrasing_intents:
  - id: getObjects
    intent: List objects at a site
    question: How do I get the root object of a site?
  - id: postObjects
    intent: Create an object under a parent
    question: How do I create a new object under a parent object?
  - id: getChildObjects
    intent: List child objects under an object
    question: How do I list the child objects under a device or folder?
  - id: getObjectIdentifier
    intent: Look up an object by fully qualified reference
    question: How do I find an object's identifier from its fully qualified reference?
  - id: getObjectsIdentifiers
    intent: Look up object identifiers by FQR
    question: How do I resolve several fully qualified references to object IDs at once?
  - id: getObject
    intent: Get an object's default view
    question: How do I read an object's default view?
  - id: patchObject
    intent: Edit an object's attributes
    question: How do I change an object's attributes?
  - id: deleteObject
    intent: Delete an object
    question: How do I delete an object?
  phrasing_ops: 16
  slug: johnson-controls-objects-api
- baseURL: https://{hostname}/api/v6
  baseurl_source: declared
  description: A collection of JSON schemas for describing enumerations and object types.
  name: Johnson Controls Schemas API
  phrasing_intents:
  - id: getEnumerationAsJsonSchema
    intent: Get an enumeration as a JSON schema
    question: How do I get a Metasys enumeration as a JSON schema?
  - id: getObjectTypeSchema
    intent: Get an object type's schema
    question: What properties can I set when creating a particular object type?
  phrasing_ops: 2
  slug: johnson-controls-schemas-api
- baseURL: https://{hostname}/api/v6
  baseurl_source: declared
  description: Operations on space-related resources.
  name: Johnson Controls Spaces API
  phrasing_intents:
  - id: getDeviceSpaces
    intent: List spaces served by a network device
    question: Which spaces are served by a given network device?
  - id: getEquipmentSpaces
    intent: List spaces served by an equipment instance
    question: What spaces does a particular piece of equipment serve?
  - id: getSpaces
    intent: List spaces (deprecated)
    question: Can I still list all spaces with the older deprecated endpoint?
  - id: getSpace
    intent: Get a single space
    question: How do I look up one space by its ID?
  - id: getChildSpaces
    intent: List spaces within a space (deprecated)
    question: Can I still list the child spaces of a space with the older deprecated call?
  - id: getSpacesTreeRoot
    intent: Get the spaces tree from the root
    question: How do I get the full spaces tree starting at the root?
  - id: getSpaceTreeChildren
    intent: Get a subtree of the spaces tree
    question: How do I fetch the spaces subtree starting at a given space?
  phrasing_ops: 7
  slug: johnson-controls-spaces-api
- baseURL: https://{hostname}/api/v6
  baseurl_source: declared
  description: 'Your Metasys system works continuously: sensors report current conditions, algorithms make adjustments, and alarms alert operators to potential issues. Streaming is how the Metasys API provides access'
  name: Johnson Controls Streaming API
  phrasing_intents:
  - id: getStream
    intent: Open or reconnect a streaming event stream
    question: How do I start receiving dynamic updates from the streaming API?
  phrasing_ops: 1
  slug: johnson-controls-streaming-api
- baseURL: https://{hostname}/api/v6
  baseurl_source: declared
  description: 'This section describes the operations you can perform on time series sample data. ### Origin of Time Series data The Metasys system has two locations from which time series samples can be retrieved. T'
  name: Johnson Controls time series API
  phrasing_intents:
  - id: getTimeSeries
    intent: List time series objects in the repository
    question: Which objects have historical time series data in the repository?
  - id: getObjectTrendedAttributes
    intent: List attributes with buffer samples
    question: Which attributes of an object have samples in its local buffer?
  - id: getRepoTrendedObject
    intent: Get a time series object from the repository
    question: Can I read the repository trend data for one object?
  - id: getRepoTrendedAttributes
    intent: List attributes with repository samples
    question: Which attributes of an object have samples in the trend repository?
  - id: getTrendedAttribute
    intent: Get one trended attribute from the repository
    question: Can I read a single attribute's repository samples for an object?
  - id: getObjectAttributeSamplesFromBuffer
    intent: Get buffer samples for an object attribute
    question: Can I read samples of an attribute from an object's local buffer?
  - id: getRepoSamples
    intent: Get repository samples for an attribute
    question: Can I read repository samples for an attribute of an object?
  - id: postRepoBatchTimeSeries
    intent: Batch repository time series requests
    question: Can I fetch several repository time series objects in one request?
  phrasing_ops: 11
  slug: johnson-controls-time-series-api
artifact_total: 43
common:
- group: other
  href: https://artifacts.apis.io/johnson-controls/capabilities/johnson-controls-capability-edges.yml
  title: Johnson Controls Business Capability Map
  type: CapabilityMap
  url: capabilities/johnson-controls-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/johnson-controls/agentic-access/johnson-controls-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/johnson-controls-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/johnson-controls/rules/johnson-controls-rules.yml
  title: ''
  type: Spectral
  url: rules/johnson-controls-rules.yml
- group: design
  href: https://artifacts.apis.io/johnson-controls/json-ld/johnson-controls-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/johnson-controls-context.jsonld
- group: design
  href: https://artifacts.apis.io/johnson-controls/vocabulary/johnson-controls-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/johnson-controls-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/johnson-controls/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/johnson-controls/data-model/johnson-controls-data-model.yml
  title: ''
  type: DataModel
  url: data-model/johnson-controls-data-model.yml
- group: build
  href: https://artifacts.apis.io/johnson-controls/cli/johnson-controls-cli.yml
  title: ''
  type: CLI
  url: cli/johnson-controls-cli.yml
- group: operate
  href: https://artifacts.apis.io/johnson-controls/changelog/johnson-controls-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/johnson-controls-changelog.yml
- group: design
  href: https://artifacts.apis.io/johnson-controls/conventions/johnson-controls-conventions.yml
  title: ''
  type: Conventions
  url: conventions/johnson-controls-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.johnsoncontrols.com/
- group: design
  href: https://artifacts.apis.io/johnson-controls/lifecycle/johnson-controls-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/johnson-controls-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/johnson-controls/errors/johnson-controls-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/johnson-controls-problem-types.yml
- group: design
  href: https://artifacts.apis.io/johnson-controls/conformance/johnson-controls-conformance.yml
  title: ''
  type: Conformance
  url: conformance/johnson-controls-conformance.yml
- group: other
  href: https://artifacts.apis.io/johnson-controls/overlays/johnson-controls-metasys-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/johnson-controls-metasys-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/johnson-controls/llms/johnson-controls-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/johnson-controls-llms.txt
- group: other
  href: https://artifacts.apis.io/johnson-controls/hosts/johnson-controls-hosts.yml
  title: ''
  type: Hosts
  url: hosts/johnson-controls-hosts.yml
- group: build
  href: https://artifacts.apis.io/johnson-controls/integrations/johnson-controls-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/johnson-controls-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/johnson-controls/vendors/johnson-controls-vendors.yml
  title: ''
  type: Vendors
  url: vendors/johnson-controls-vendors.yml
- group: build
  href: https://artifacts.apis.io/johnson-controls/packages/johnson-controls-packages.yml
  title: ''
  type: SDKs
  url: packages/johnson-controls-packages.yml
- group: build
  href: https://artifacts.apis.io/johnson-controls/packages/johnson-controls-packages.yml
  title: ''
  type: Packages
  url: packages/johnson-controls-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.johnsoncontrols.com/security
- group: start
  title: ''
  type: GettingStarted
  url: https://www.johnsoncontrols.com/services-and-support/fire-maintenance-and-support/connected-sprinkler-service/onboarding
- group: auth
  href: https://artifacts.apis.io/johnson-controls/authentication/johnson-controls-authentication.yml
  title: ''
  type: Authentication
  url: authentication/johnson-controls-authentication.yml
- group: auth
  href: https://artifacts.apis.io/johnson-controls/security/johnson-controls-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/johnson-controls-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/johnson-controls/security/johnson-controls-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/johnson-controls-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/johnsoncontrols
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/johnson-controls
- group: company
  title: ''
  type: Website
  url: https://www.johnsoncontrols.com/
- group: other
  title: ''
  type: OpenBlue
  url: https://www.johnsoncontrols.com/openblue
- group: docs
  title: ''
  type: Documentation
  url: https://jci-metasys.github.io/api-landing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jci-metasys
- group: operate
  title: ''
  type: Support
  url: https://www.johnsoncontrols.com/services-and-support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.johnsoncontrols.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.johnsoncontrols.com/trust-center/privacy
- group: start
  title: ''
  type: Login
  url: https://www.johnsoncontrols.com/login
- group: company
  title: ''
  type: Newsroom
  url: https://www.johnsoncontrols.com/media-center/news
- group: commercial
  href: https://artifacts.apis.io/johnson-controls/terms/johnson-controls-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/johnson-controls-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/johnson-controls/privacy/johnson-controls-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/johnson-controls-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/johnson-controls/eligibility/johnson-controls-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/johnson-controls-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/johnson-controls/ai-preferences/johnson-controls-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/johnson-controls-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/johnson-controls/data-license/johnson-controls-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/johnson-controls-data-license.yml
created: '2026-03-24'
description: Johnson Controls is a global diversified technology and multi-industrial leader serving customers in over 150 countries, providing products, services, and solutions for buildings (HVAC, fire, security, building automation), energy storage, and connected building platforms (Metasys, OpenBlue). Its developer surface is the Metasys REST API, served by each customer's own Metasys site director and documented publicly (with a versioned OpenAPI reference) at jci-metasys.github.io/api-landing.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/johnson-controls.png
json_schemas:
- name: activities
  property_count: 5
  slug: johnson-controls-activities
- name: alarm
  property_count: 24
  slug: johnson-controls-alarm
- name: audit
  property_count: 24
  slug: johnson-controls-audit
- name: condition
  property_count: 0
  slug: johnson-controls-condition
- name: effectivePermissions
  property_count: 2
  slug: johnson-controls-effective-permissions
- name: Equipment
  property_count: 17
  slug: johnson-controls-equipment-item
- name: equipmentPoints
  property_count: 5
  slug: johnson-controls-equipment-points
- name: Object Tree
  property_count: 3
  slug: johnson-controls-get-objects-response
- name: loginRequest
  property_count: 2
  slug: johnson-controls-login-request
- name: networkDevice
  property_count: 26
  slug: johnson-controls-network-device
- name: Samples
  property_count: 6
  slug: johnson-controls-objects-attribute-samples-response
- name: points
  property_count: 5
  slug: johnson-controls-points
- name: post-objects-request
  property_count: 4
  slug: johnson-controls-post-objects-request
- name: Time Series Samples Retrieval Success
  property_count: 8
  slug: johnson-controls-repo-attribute-samples-response
- name: Time Series Get Trended Object Retrieval Success
  property_count: 5
  slug: johnson-controls-repo-trended-object-response
- name: Space
  property_count: 12
  slug: johnson-controls-schemas-space
- name: spacesInTree
  property_count: 2
  slug: johnson-controls-spaces-in-tree
- name: spaces
  property_count: 5
  slug: johnson-controls-spaces
- name: Standard Error
  property_count: 5
  slug: johnson-controls-standard-error-message
- name: Time series streaming subscription request payload
  property_count: 1
  slug: johnson-controls-time-series-streaming-subscription-request
- name: Time Series Get Trended Attributes Retrieval Success
  property_count: 3
  slug: johnson-controls-trended-attributes-response
- name: views
  property_count: 0
  slug: johnson-controls-views
jsonld:
- class_count: 62
  name: Johnson Controls Context
  property_count: 116
  slug: johnson-controls-context
layout: provider
modified: '2026-10-20'
name: Johnson Controls
nav: Providers
network: true
overview: 'Johnson Controls publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Activities API, Alarms API, Audits API, and 8 more. Tagged areas include Building Automation, Energy Storage, Fire & Security, HVAC, and Smart Buildings.


  The Johnson Controls catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Johnson Controls'' developer surface includes CLI, changelog, getting-started guide, authentication, documentation, support, and 36 more developer resources.'
plans:
- name: Johnson Controls Plans Pricing
  plan_count: 0
  slug: johnson-controls-plans-pricing
press:
- date: ''
  title: How AI is Transforming the Built Environment
  url: https://www.johnsoncontrols.co.uk/media-center/2024/april/ai-in-the-built-environment
- date: ''
  title: Johnson Controls completes sale of residential and light ...
  url: https://www.johnsoncontrols.com/media-center/news/press-releases/2025/08/01/johnson-controls-completes-sale-of-residential-and-light-commercial-hvac-business
- date: ''
  title: Johnson Controls launches series of thermal management ...
  url: https://www.prnewswire.com/news-releases/johnson-controls-launches-series-of-thermal-management-reference-design-guides-for-gigawatt-scale-ai-data-centers-302676158.html
- date: ''
  title: Scaling AI means delivering data centers on time ...
  url: https://www.facebook.com/JohnsonControls/posts/scaling-ai-means-delivering-data-centers-on-time-anywhere-johnson-controls-is-gr/1168072228697473/
- date: ''
  title: Johnson Controls expands AI features in OpenBlue digital ...
  url: https://www.johnsoncontrols.com/media-center/news/press-releases/2024/11/12/johnson-controls-expands-ai-features-in-openblue
random_paper: 16
rate_limits:
- limit_count: 0
  name: Johnson Controls Rate Limits
  slug: johnson-controls-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Johnson Controls API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: johnson-controls-rules
score:
  band: developing
  composite: 51.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 13.2
      score: 21.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.5
  coverage:
    artifact_dirs: 42
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 51.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/johnson-controls/johnson-controls-2026-06-20T183753.png
security:
- kind: authentication
  name: Johnson Controls Authentication
  slug: johnson-controls-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Johnson Controls Domain Security
  slug: johnson-controls-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Johnson Controls Trust Center
  slug: johnson-controls-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, FedRAMP, GDPR
skill_count: 2
skills:
- name: command-an-object
  slug: johnson-controls-command-an-object
  url: https://artifacts.apis.io/johnson-controls/skills/johnson-controls-command-an-object.md
- name: read-object-attributes
  slug: johnson-controls-read-object-attributes
  url: https://artifacts.apis.io/johnson-controls/skills/johnson-controls-read-object-attributes.md
slug: johnson-controls
tags:
- Building Automation
- Energy Storage
- Fire & Security
- HVAC
- Smart Buildings
- Fortune 100
website: https://www.johnsoncontrols.com/
---
