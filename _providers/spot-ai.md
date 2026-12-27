---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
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
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Spot Agentic Access
  operation_count: 43
  slug: spot-agentic-access
  summary_line: 43 operations · 22 acting
- acting_count: 24
  human_in_the_loop: 0
  name: Spot AI Agentic Access
  operation_count: 48
  slug: spot-ai-agentic-access
  summary_line: 48 operations · 24 acting
api_count: 18
apis:
- baseURL: https://dev-api.spot.ai/
  baseurl_source: declared
  description: The Analytics API from Spot AI — 3 operation(s) for analytics.
  name: Spot AI Analytics API
  phrasing_intents:
  - id: Counting
    intent: Count people, vehicles or forklifts in a camera
    question: How many people walked past a camera in a day?
  - id: Idle
    intent: Find idle events for people, vehicles or forklifts
    question: When did people or vehicles stand idle in front of a camera?
  - id: Presence
    intent: Get presence events for people, vehicles or forklifts
    question: Did a person or vehicle stay in front of a camera long enough to count as present?
  phrasing_ops: 3
  slug: spot-ai-analytics-api
- baseURL: https://dev-api.spot.ai/
  baseurl_source: declared
  description: The Appliances API from Spot AI — 2 operation(s) for appliances.
  name: Spot AI Appliances API
  phrasing_intents:
  - id: GetAppliance
    intent: Get one appliance
    question: What is the status of a single appliance?
  - id: GetAppliances
    intent: List appliances
    question: Which appliances are deployed in my organization?
  phrasing_ops: 2
  slug: spot-ai-appliances-api
- baseURL: https://dev-api.spot.ai/
  baseurl_source: declared
  description: The Audio API from Spot AI — 1 operation(s) for audio.
  name: Spot AI Audio API
  phrasing_intents:
  - id: PlayAudio
    intent: Play an audio file through a camera
    question: How do I play a recorded message through a camera's speakers?
  phrasing_ops: 1
  slug: spot-ai-audio-api
- baseURL: https://dev-api.spot.ai/
  baseurl_source: declared
  description: The Cameras API from Spot AI — 8 operation(s) for cameras.
  name: Spot AI Cameras API
  phrasing_intents:
  - id: CreateHistoricalFootage
    intent: Request historical footage for a camera
    question: How do I get a camera's footage from last month stored?
  - id: CreateSharedCameraSearch
    intent: Create a shareable camera search view
    question: Can I share a camera search view with a link that expires?
  - id: GetCameraById
    intent: Get a camera's details
    question: What is the model and status of a specific camera?
  - id: GetCameraCount
    intent: Count enabled cameras
    question: How many cameras does my organization have enabled?
  - id: GetCameras
    intent: List cameras
    question: Which cameras are online or offline?
  - id: GetHistoricalFootage
    intent: Check a historical footage request
    question: Has my historical footage job finished?
  - id: GetLiveUrl
    intent: Get live stream URLs for cameras
    question: How do I get a live stream URL for several cameras?
  - id: GetSharedCameraSearch
    intent: Get a shared camera search view
    question: What are the details of a shared camera search link?
  phrasing_ops: 9
  slug: spot-ai-cameras-api
- baseURL: https://dev-api.spot.ai/
  baseurl_source: declared
  description: The Embeds API from Spot AI — 2 operation(s) for embeds.
  name: Spot AI Embeds API
  phrasing_intents:
  - id: GenerateLiveEmbedUrl
    intent: Generate an embeddable URL for a live feed
    question: How do I embed a live camera feed in a website?
  - id: GenerateVodEmbedUrl
    intent: Generate an embeddable URL for a VOD clip
    question: How do I embed a recorded clip from a camera?
  phrasing_ops: 2
  slug: spot-ai-embeds-api
- baseURL: https://dev-api.spot.ai/
  baseurl_source: declared
  description: The Historical Footage API from Spot AI — 2 operation(s) for historical footage.
  name: Spot AI Historical Footage API
  phrasing_intents:
  - id: CreateHistoricalFootage
    intent: Request historical footage for a camera
    question: How do I get a camera's recorded footage from last month?
  - id: GetHistoricalFootage
    intent: Check a historical footage request
    question: Has my historical footage request finished?
  phrasing_ops: 2
  slug: spot-ai-historical-footage-api
- baseURL: https://dev-api.spot.ai/
  baseurl_source: declared
  description: The Integration Devices API from Spot AI — 3 operation(s) for integration devices.
  name: Spot AI Integration Devices API
  phrasing_intents:
  - id: CreateIntegrationDevice
    intent: Create an integration device with cameras
    question: How do I group several cameras under one integration device?
  - id: GetAllDevicesForIntegration
    intent: List integration devices and their cameras
    question: Which cameras are linked to each integration device?
  - id: DeleteIntegrationDevice
    intent: Delete an integration device and its events
    question: What happens to events when I delete an integration device?
  - id: GetIntegrationDeviceById
    intent: Get an integration device and its cameras
    question: What cameras are attached to a specific integration device?
  - id: UpdateIntegrationDeviceProperties
    intent: Rename or retag an integration device
    question: Can I rename an integration device?
  - id: UpdateIntegrationDeviceCameras
    intent: Change the cameras on an integration device
    question: Can I swap the cameras linked to an integration device?
  phrasing_ops: 6
  slug: spot-ai-integration-devices-api
- baseURL: https://dev-api.spot.ai/
  baseurl_source: declared
  description: The Integration Event Types API from Spot AI — 2 operation(s) for integration event types.
  name: Spot AI Integration Event Types API
  phrasing_intents:
  - id: CreateIntegrationEventType
    intent: Create an integration event type
    question: How do I define a new event type for my integration?
  - id: GetAllEventTypesForIntegration
    intent: List an integration's event types
    question: Which event types are defined for my integration?
  - id: DeleteIntegrationEventType
    intent: Delete an integration event type
    question: What happens to events when I delete an event type?
  - id: GetIntegrationEventTypeById
    intent: Get an integration event type
    question: What schema does a given event type use?
  - id: UpdateIntegrationEventType
    intent: Update an integration event type
    question: Can I rename an existing event type?
  phrasing_ops: 5
  slug: spot-ai-integration-event-types-api
- baseURL: https://dev-api.spot.ai/
  baseurl_source: declared
  description: The Integration Events API from Spot AI — 3 operation(s) for integration events.
  name: Spot AI Integration Events API
  phrasing_intents:
  - id: CreateIntegrationEvents
    intent: Import a batch of integration events
    question: How do I bulk import events from my integration into Spot?
  - id: DeleteIntegrationEvent
    intent: Delete an integration event
    question: How do I remove an event from an integration?
  - id: UpdateIntegrationEvent
    intent: Update an integration event
    question: How do I change the duration or buffer of an existing integration event?
  - id: GetIntegrationEvents
    intent: List integration events
    question: Which events has my integration recorded?
  - id: IntegrationEventIngestionWebhook
    intent: Ingest a single integration event
    question: How do I send one event from a device to an integration?
  phrasing_ops: 5
  slug: spot-ai-integration-events-api
- baseURL: https://dev-api.spot.ai/
  baseurl_source: declared
  description: The Integrations API from Spot AI — 2 operation(s) for integrations.
  name: Spot AI Integrations API
  phrasing_intents:
  - id: CreateIntegration
    intent: Create a new integration
    question: How do I create a new integration?
  - id: GetAllIntegrations
    intent: List integrations in my organization
    question: Which integrations can I access in my Spot organization?
  - id: DeleteIntegration
    intent: Delete an integration
    question: Does deleting an integration also remove its devices and event types?
  - id: GetIntegration
    intent: Get an integration's details
    question: What type and name does a specific integration have?
  - id: UpdateIntegration
    intent: Rename an existing integration
    question: Can I rename an integration I already created?
  phrasing_ops: 5
  slug: spot-ai-integrations-api
- baseURL: https://dev-api.spot.ai/
  baseurl_source: declared
  description: The Locations API from Spot AI — 1 operation(s) for locations.
  name: Spot AI Locations API
  phrasing_intents:
  - id: GetLocations
    intent: List locations
    question: Which locations do I have access to?
  phrasing_ops: 1
  slug: spot-ai-locations-api
- baseURL: https://dev-api.spot.ai/
  baseurl_source: declared
  description: The LPI API from Spot AI — 1 operation(s) for lpi.
  name: Spot AI LPI API
  phrasing_intents:
  - id: CreateInterestList
    intent: Create a licence plate interest list
    question: How do I create a new licence plate interest list?
  - id: GetInterestLists
    intent: List licence plate interest lists
    question: Which licence plate interest lists have I created?
  phrasing_ops: 2
  slug: spot-ai-lpi-api
- baseURL: https://dev-api.spot.ai/
  baseurl_source: declared
  description: The LPR API from Spot AI — 1 operation(s) for lpr.
  name: Spot AI LPR API
  phrasing_intents:
  - id: LprReport
    intent: Get license plate recognition report for a camera
    question: How many license plates did a camera read over a date range?
  phrasing_ops: 1
  slug: spot-ai-lpr-api
- baseURL: https://dev-api.spot.ai/
  baseurl_source: declared
  description: The Shared Search API from Spot AI — 2 operation(s) for shared search.
  name: Spot AI Shared Search API
  phrasing_intents:
  - id: CreateSharedCameraSearch
    intent: Create a shared camera search view
    question: How do I share a camera search view with a link?
  - id: GetSharedCameraSearch
    intent: Get a shared camera search view
    question: What cameras and time range does a shared camera search link cover?
  - id: UpdateSharedCameraSearch
    intent: Update a shared camera search view
    question: Can I change the start and end time of a shared camera search?
  phrasing_ops: 3
  slug: spot-ai-shared-search-api
- baseURL: https://dev-api.spot.ai/
  baseurl_source: declared
  description: The Zones API from Spot AI — 1 operation(s) for zones.
  name: Spot AI Zones API
  phrasing_intents:
  - id: GetZones
    intent: List the zones defined on a camera
    question: What zones have I defined on a camera?
  phrasing_ops: 1
  slug: spot-ai-zones-api
artifact_total: 43
asyncapis:
- description: ''
  name: Spot Webhooks
  slug: spot-webhooks
collections:
- collection_type: open
  name: Spot AI — Spot Connect (beta) Analytics API
  slug: open-spot-analytics-api
- collection_type: open
  name: Spot AI — Spot Connect (beta) Analytics Appliances API
  slug: open-spot-appliances-api
- collection_type: open
  name: Spot AI — Spot Connect (beta) Analytics Audio API
  slug: open-spot-audio-api
- collection_type: open
  name: Spot AI — Spot Connect (beta) Analytics Cameras API
  slug: open-spot-cameras-api
- collection_type: open
  name: Spot AI — Spot Connect (beta) Analytics Embeds API
  slug: open-spot-embeds-api
- collection_type: open
  name: Spot AI — Spot Connect (beta) Analytics Historical Footage API
  slug: open-spot-historical-footage-api
- collection_type: open
  name: Spot AI — Spot Connect (beta) Analytics Integration Devices API
  slug: open-spot-integration-devices-api
- collection_type: open
  name: Spot AI — Spot Connect (beta) Analytics Integration Event Types API
  slug: open-spot-integration-event-types-api
- collection_type: open
  name: Spot AI — Spot Connect (beta) Analytics Integration Events API
  slug: open-spot-integration-events-api
- collection_type: open
  name: Spot AI — Spot Connect (beta) Analytics Integrations API
  slug: open-spot-integrations-api
- collection_type: open
  name: Spot AI — Spot Connect (beta) Analytics Locations API
  slug: open-spot-locations-api
- collection_type: open
  name: Spot AI — Spot Connect (beta) Analytics LPI API
  slug: open-spot-lpi-api
- collection_type: open
  name: Spot AI — Spot Connect (beta) Analytics LPR API
  slug: open-spot-lpr-api
- collection_type: open
  name: Spot AI — Spot Connect (beta) Analytics Shared Search API
  slug: open-spot-shared-search-api
- collection_type: open
  name: Spot AI — Spot Connect (beta) Analytics Zones API
  slug: open-spot-zones-api
common:
- group: auth
  href: https://artifacts.apis.io/spot-ai/security/spot-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spot-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/spot-ai/plans/spot-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spot-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/spot-ai/security/spot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spot-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spot-ai/security/spot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spot-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/spot-ai/agentic-access/spot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spot-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spot-ai/authentication/spot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spot-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.spot.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.spot.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.spot.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.spot.ai/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.spot.ai/reference/authentication
- group: operate
  title: ''
  type: Support
  url: https://www.spot.ai/support
- group: company
  title: ''
  type: Blog
  url: https://www.spot.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spot.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.spot.ai/
- group: start
  title: ''
  type: Login
  url: https://dashboard.spot.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spot.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spot.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spotai
- group: auth
  title: ''
  type: Security
  url: https://www.spot.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.spot.ai/security
- group: agent
  href: https://artifacts.apis.io/spot-ai/llms/spot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spot-llms.txt
- group: design
  href: https://artifacts.apis.io/spot-ai/errors/spot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spot-ai/conventions/spot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spot-conventions.yml
- group: design
  href: https://artifacts.apis.io/spot-ai/lifecycle/spot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spot-ai/conformance/spot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spot-conformance.yml
- group: design
  href: https://artifacts.apis.io/spot-ai/data-model/spot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spot-data-model.yml
- group: design
  href: https://artifacts.apis.io/spot-ai/asyncapi/spot-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spot-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/spot-ai/mcp/spot-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/spot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spot-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/spot-ai/overlays/spot-devices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spot-devices-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/spot-ai/terms/spot-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spot-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spot-ai/compliance/spot-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spot-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/spot-ai/eligibility/spot-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spot-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/spot-ai/data-license/spot-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spot-ai-data-license.yml
created: '2026-07-17'
description: 'Spot AI is a physical-security video-AI platform that turns surveillance cameras into AI agents which monitor spaces 24/7, detect suspicious activity, and trigger automated responses across retail, manufacturing, construction, healthcare, and education. The Spot AI Developer API is a JSON REST API on https://dev-api.spot.ai/ (bearer API-key auth) with three surfaces: Devices (locations, appliances, cameras, live/VOD embeds, historical footage, zones, shared searches, audio playback), Intelligence (people/vehicle counting, idle/presence analytics, and License Plate Recognition interest lists), and Spot Connect (a beta integrations platform that links external business events to camera footage via integrations, devices, event types, and events, with signed RSA256 webhooks for real-time delivery).'
finops:
- has_sources: true
  method: derived
  name: Spot AI Finops
  primary_unit: ''
  service_category: ''
  slug: spot-ai-finops
  template: true
image: https://cdn.prod.website-files.com/5fe2250e2f83cc02cbfefbcf/68ae36e3393364b50b65e143_Spot%20AI.png
layout: provider
modified: '2026-07-21'
name: Spot AI
nav: Providers
network: true
overview: 'Spot AI publishes 18 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Analytics API, Appliances API, Audio API, and 12 more. Tagged areas include Company, Video, Physical Security, Surveillance, and Computer Vision.


  The Spot AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Spot AI''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: Spot AI Plans Pricing
  plan_count: 0
  slug: spot-ai-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Spot AI API Rules
  rule_count: 62
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 11
  slug: spot-ai-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.11
  coverage:
    artifact_dirs: 33
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 58.8
    developer_ergonomics: 57.6
    discoverability: 78.6
    operational_transparency: 21.4
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spot-ai/spot-2026-08-17T082037.png
security:
- kind: authentication
  name: Spot Authentication
  slug: spot-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Spot AI Domain Security
  slug: spot-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: domain-security
  name: Spot Domain Security
  slug: spot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Spot Trust Center
  slug: spot-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 3
skills:
- name: Browse the camera estate and open a live view
  slug: spot-camera-live-view
  url: https://artifacts.apis.io/spot-ai/skills/spot-camera-live-view.md
- name: Stand up a Spot Connect integration and ingest business events
  slug: spot-connect-ingest-events
  url: https://artifacts.apis.io/spot-ai/skills/spot-connect-ingest-events.md
- name: Monitor license plates with an LPR interest list
  slug: spot-lpr-interest-list
  url: https://artifacts.apis.io/spot-ai/skills/spot-lpr-interest-list.md
slug: spot-ai
tags:
- Company
- Video
- Physical Security
- Surveillance
- Computer Vision
- Artificial Intelligence
- Camera
- Analytics
- License Plate Recognition
- Webhook
- Integration
website: https://www.spot.ai/
---
