---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    event_surface_described: documented
    idempotency: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 8
  name: Coram AI Agentic Access
  operation_count: 44
  slug: coram-ai-agentic-access
  summary_line: 44 operations · 23 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.coram.ai/developer-api
  baseurl_source: declared
  description: The alerts API from Coram Ai — 5 operation(s) for alerts.
  name: Coram Ai Alerts API
  slug: coram-ai-alerts-api
- baseURL: https://api.coram.ai/developer-api
  baseurl_source: declared
  description: Organize cameras into logical collections for easier management. Camera groups allow you to categorize cameras by location, purpose, or any custom criteria. Use these endpoints to create, update, list
  name: Coram Ai Camera Groups API
  slug: coram-ai-camera-groups-api
- baseURL: https://api.coram.ai/developer-api
  baseurl_source: declared
  description: Manage individual cameras within your organization. Use these endpoints to register new cameras, update camera settings, retrieve camera information and status, move cameras between locations, and del
  name: Coram Ai Cameras API
  slug: coram-ai-cameras-api
- baseURL: https://api.coram.ai/developer-api
  baseurl_source: declared
  description: List access control doors and trigger momentary remote unlocks. The same per-door permission checks the in-app unlock flow runs apply here — a key whose creator cannot unlock a door in the UI cannot u
  name: Coram Ai Doors API
  slug: coram-ai-doors-api
- baseURL: https://api.coram.ai/developer-api
  baseurl_source: declared
  description: Query access control device events (card scans, REX presses, forced-open / held-open alarms, battery alerts, …) and fetch the MP4 video clip recorded by the door's primary camera around an event's tim
  name: Coram Ai Events API
  slug: coram-ai-events-api
- baseURL: https://api.coram.ai/developer-api
  baseurl_source: declared
  description: Manage physical site configurations where cameras and NVRs are deployed. Locations represent your facilities, buildings, or areas. Use these endpoints to create, update, list, and delete locations.
  name: Coram Ai Locations API
  slug: coram-ai-locations-api
- baseURL: https://api.coram.ai/developer-api
  baseurl_source: declared
  description: Control and monitor Network Video Recorders (NVRs) in your infrastructure. NVRs are hardware devices that record and store video from connected cameras. Use these endpoints to register NVRs, update th
  name: Coram Ai Nvrs API
  slug: coram-ai-nvrs-api
- baseURL: https://api.coram.ai/developer-api
  baseurl_source: declared
  description: Bulk-import your school reunification roster — schools, students (with guardians), teachers, staff, and class sections — programmatically, the API equivalent of the in-app CSV upload. Each import is a
  name: Coram Ai Reunification API
  slug: coram-ai-reunification-api
- baseURL: https://api.coram.ai/developer-api
  baseurl_source: declared
  description: View user credentials and assign or remove cards.
  name: Coram Ai Credentials API
  slug: coram-ai-credentials-api
- baseURL: https://api.coram.ai/developer-api
  baseurl_source: declared
  description: Choose which doors users can unlock and when.
  name: Coram Ai Permissions API
  slug: coram-ai-permissions-api
- baseURL: https://api.coram.ai/developer-api
  baseurl_source: declared
  description: List archive metadata and tags for your organization.
  name: Coram Ai Archives API
  slug: coram-ai-archives-api
- baseURL: https://api.coram.ai/developer-api
  baseurl_source: declared
  description: A download is a background job that exports recorded video from your cameras as MP4 files.
  name: Coram Ai Downloads API
  slug: coram-ai-downloads-api
- baseURL: https://api.coram.ai/developer-api
  baseurl_source: declared
  description: Create face profiles from photos so Coram recognizes people on your cameras, and list, read or delete them. You must hold each guest's consent for biometric processing before you send their photo.
  name: Coram Ai Face Profiles API
  slug: coram-ai-face-profiles-api
- baseURL: https://api.coram.ai/developer-api
  baseurl_source: declared
  description: Recover webhook deliveries your endpoint never received. When a delivery fails on its last retry, Coram keeps the exact body it tried to send for 7 days. Fetch those bodies here and pass them to the c
  name: Coram Ai Webhooks API
  slug: coram-ai-webhooks-api
artifact_total: 77
collections:
- collection_type: open
  name: Coram alerts API
  slug: open-coram-ai-alerts-api
- collection_type: open
  name: Coram alerts camera-groups API
  slug: open-coram-ai-camera-groups-api
- collection_type: open
  name: Coram alerts cameras API
  slug: open-coram-ai-cameras-api
- collection_type: open
  name: Coram alerts doors API
  slug: open-coram-ai-doors-api
- collection_type: open
  name: Coram alerts events API
  slug: open-coram-ai-events-api
- collection_type: open
  name: Coram alerts locations API
  slug: open-coram-ai-locations-api
- collection_type: open
  name: Coram alerts nvrs API
  slug: open-coram-ai-nvrs-api
- collection_type: open
  name: Coram alerts reunification API
  slug: open-coram-ai-reunification-api
common:
- group: commercial
  href: https://artifacts.apis.io/coram-ai/plans/coram-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coram-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coram-ai/rules/coram-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/coram-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/coram-ai/json-ld/coram-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coram-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/coram-ai/vocabulary/coram-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coram-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/coram-ai/conventions/coram-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/coram-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/coram-ai/lifecycle/coram-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/coram-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coram-ai/errors/coram-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coram-ai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/coram-ai/llms/coram-ai-help-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coram-ai-help-llms.txt
- group: auth
  href: https://artifacts.apis.io/coram-ai/well-known/coram-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coram-ai-help-security.txt
- group: auth
  href: https://artifacts.apis.io/coram-ai/well-known/coram-ai-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coram-ai-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/coram-ai/well-known/coram-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coram-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/coram-ai/hosts/coram-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/coram-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/coram-ai/integrations/coram-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/coram-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coram-ai/vendors/coram-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/coram-ai-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.coram.ai/glossary/webhook
- group: company
  title: ''
  type: Newsroom
  url: https://www.coram.ai/newsroom
- group: other
  href: https://artifacts.apis.io/coram-ai/capabilities/coram-ai-capability-edges.yml
  title: Coram Ai Business Capability Map
  type: X-CapabilityMap
  url: capabilities/coram-ai-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.coram.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.coram.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.coram.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.coram.ai/
- group: auth
  href: https://artifacts.apis.io/coram-ai/authentication/coram-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coram-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/coram-ai/mcp/coram-ai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/coram-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coram-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/coram-ai/agentic-access/coram-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coram-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/coram-ai/conventions/coram-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coram-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/coram-ai/errors/coram-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/coram-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/coram-ai/data-model/coram-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coram-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/coram-ai/conformance/coram-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coram-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/coram-ai/overlays/coram-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coram-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coram-ai/llms/coram-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coram-ai-llms.txt
- group: design
  href: https://artifacts.apis.io/coram-ai/lifecycle/coram-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coram-ai-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coram.ai
- group: operate
  href: https://artifacts.apis.io/coram-ai/changelog/coram-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coram-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/coram-ai/security/coram-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coram-ai-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.coram.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://help.coram.ai/en/
- group: start
  title: ''
  type: SignUp
  url: https://app.coram.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coram.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coram.ai/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://coram.ai
- group: auth
  title: Coram Trust Center
  type: Security
  url: https://security.coram.ai/
- group: commercial
  href: https://artifacts.apis.io/coram-ai/terms/coram-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coram-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coram-ai/privacy/coram-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coram-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coram-ai/eligibility/coram-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coram-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coram-ai/ai-preferences/coram-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coram-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coram-ai/data-license/coram-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coram-ai-data-license.yml
created: '2026-07-17'
description: Coram AI is an AI-native unified physical security platform that brings video surveillance, access control, emergency management, and visitor verification into a single cloud system that works with existing IP cameras. Its Developer API offers programmatic access to cameras, camera groups, NVRs, locations, access-control doors and events, and firearm-detection alerts, plus bulk school-reunification roster imports. Features include natural-language AI video search, firearm and fall detection, license plate and facial recognition, tailgating alerts, and remote door unlock. Coram is backed by 8VC and Battery Ventures.
image: https://cdn.prod.website-files.com/630e00312de75c578a95ebfb/6a1ed1f27828fd211e840fd7_Open%20Graph.png
json_schemas:
- name: AlertClipResponse
  property_count: 7
  slug: coram-ai-alert-clip-response
- name: AlertDetailsResponse
  property_count: 5
  slug: coram-ai-alert-details-response
- name: CameraGroupList
  property_count: 2
  slug: coram-ai-camera-group-list
- name: CreateCameraGroupPayload
  property_count: 1
  slug: coram-ai-create-camera-group-payload
- name: CreateCameraGroupResponse
  property_count: 1
  slug: coram-ai-create-camera-group-response
- name: CreateDownloadRequest
  property_count: 5
  slug: coram-ai-create-download-request
- name: CreateDownloadResponse
  property_count: 2
  slug: coram-ai-create-download-response
- name: CreateFaceProfileRequest
  property_count: 2
  slug: coram-ai-create-face-profile-request
- name: CreateFaceProfileResponse
  property_count: 5
  slug: coram-ai-create-face-profile-response
- name: CreateFirearmAlertRequest
  property_count: 7
  slug: coram-ai-create-firearm-alert-request
- name: CreateLocationPayload
  property_count: 3
  slug: coram-ai-create-location-payload
- name: CreateLocationResponse
  property_count: 3
  slug: coram-ai-create-location-response
- name: CredentialList
  property_count: 2
  slug: coram-ai-credential-list
- name: Credential
  property_count: 5
  slug: coram-ai-credential
- name: DeleteCameraResponse
  property_count: 3
  slug: coram-ai-delete-camera-response
- name: DeveloperArchiveList
  property_count: 2
  slug: coram-ai-developer-archive-list
- name: DoorList
  property_count: 2
  slug: coram-ai-door-list
- name: DownloadList
  property_count: 2
  slug: coram-ai-download-list
- name: Download
  property_count: 8
  slug: coram-ai-download
- name: EventClipResponse
  property_count: 7
  slug: coram-ai-event-clip-response
- name: EventList
  property_count: 2
  slug: coram-ai-event-list
- name: FaceProfileList
  property_count: 2
  slug: coram-ai-face-profile-list
- name: FaceProfile
  property_count: 4
  slug: coram-ai-face-profile
- name: FailedWebhookDeliveryList
  property_count: 2
  slug: coram-ai-failed-webhook-delivery-list
- name: FirearmAlertFeedbackRequest
  property_count: 3
  slug: coram-ai-firearm-alert-feedback-request
- name: FirearmAlertFeedbackResponse
  property_count: 6
  slug: coram-ai-firearm-alert-feedback-response
- name: FirearmAlertResponse
  property_count: 9
  slug: coram-ai-firearm-alert-response
- name: LocationList
  property_count: 2
  slug: coram-ai-location-list
- name: MoveCameraResponse
  property_count: 3
  slug: coram-ai-move-camera-response
- name: NVRList
  property_count: 2
  slug: coram-ai-nvrlist
- name: PermissionInput
  property_count: 6
  slug: coram-ai-permission-input
- name: PermissionList
  property_count: 2
  slug: coram-ai-permission-list
- name: Permission
  property_count: 7
  slug: coram-ai-permission
- name: PingSuccessResponse
  property_count: 2
  slug: coram-ai-ping-success-response
- name: RegisterCameraRequest
  property_count: 2
  slug: coram-ai-register-camera-request
- name: RegisterCameraResponse
  property_count: 3
  slug: coram-ai-register-camera-response
- name: RegisterNVRPayload
  property_count: 2
  slug: coram-ai-register-nvrpayload
- name: RegisterNVRResponse
  property_count: 3
  slug: coram-ai-register-nvrresponse
- name: ReunificationImportInput
  property_count: 6
  slug: coram-ai-reunification-import-input
- name: ReunificationImportStatus
  property_count: 17
  slug: coram-ai-reunification-import-status
- name: SpeedTestFailureResponse
  property_count: 2
  slug: coram-ai-speed-test-failure-response
- name: SpeedTestSuccessResponse
  property_count: 2
  slug: coram-ai-speed-test-success-response
- name: UnlockResponse
  property_count: 1
  slug: coram-ai-unlock-response
- name: UpdateCameraPayload
  property_count: 7
  slug: coram-ai-update-camera-payload
- name: UpdateCameraResponse
  property_count: 3
  slug: coram-ai-update-camera-response
jsonld:
- class_count: 120
  name: Coram Ai Context
  property_count: 144
  slug: coram-ai-context
layout: provider
modified: '2026-12-24'
name: Coram AI
nav: Providers
network: true
overview: 'Coram AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Alerts API, Camera Groups API, Cameras API, and 11 more. Tagged areas include Company, Physical Security, Video Surveillance, Access Control, and Artificial Intelligence.


  The Coram AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Coram AI''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, engineering blog, support, and 40 more developer resources.'
plans:
- name: Coram AI Plans Pricing
  plan_count: 1
  slug: coram-ai-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Coram AI Rate Limits
  slug: coram-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Coram AI API Rules
  rule_count: 64
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 12
  slug: coram-ai-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.98
  coverage:
    artifact_dirs: 44
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.7
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 57.6
    discoverability: 85.7
    operational_transparency: 57.1
  previous_composite: 47.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coram-ai/coram-ai-2026-07-25T210425.png
security:
- kind: authentication
  name: Coram AI Authentication
  slug: coram-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Coram AI Domain Security
  slug: coram-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: coram-ai-access-control-response
  slug: coram-ai-access-control-response
  url: https://artifacts.apis.io/coram-ai/skills/coram-ai-access-control-response.md
- name: coram-ai-firearm-alert-lifecycle
  slug: coram-ai-firearm-alert-lifecycle
  url: https://artifacts.apis.io/coram-ai/skills/coram-ai-firearm-alert-lifecycle.md
- name: coram-ai-onboard-camera-infrastructure
  slug: coram-ai-onboard-camera-infrastructure
  url: https://artifacts.apis.io/coram-ai/skills/coram-ai-onboard-camera-infrastructure.md
slug: coram-ai
tags:
- Company
- Physical Security
- Video Surveillance
- Access Control
- Artificial Intelligence
- Security Cameras
- Emergency Management
- Computer Vision
website: https://coram.ai
---
