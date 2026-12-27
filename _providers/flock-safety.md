---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 1
  name: Flock Safety Agentic Access
  operation_count: 43
  slug: flock-safety-agentic-access
  summary_line: 43 operations · 26 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.flocksafety.com/api/v3
  baseurl_source: declared
  description: The Alerts API from Flock Safety — 3 operation(s) for alerts.
  name: Flock Safety Alerts API
  phrasing_intents:
  - id: getAlertsByAlertId
    intent: Get a single alert
    question: Can I fetch one alert by its ID?
  - id: putAlertsByAlertId
    intent: Update an existing alert
    question: Can I change the title or priority of an alert already in FlockOS?
  - id: getAlerts
    intent: List recent alerts
    question: What recent alerts are showing in FlockOS?
  - id: postAlerts
    intent: Create a generic alert
    question: How do I create a new alert that shows up in FlockOS?
  - id: postAlertsByAlertIdClose
    intent: Close an alert
    question: How do I make an alert stop showing in FlockOS?
  phrasing_ops: 5
  slug: flock-safety-alerts-api
- baseURL: https://api.flocksafety.com/api/v3
  baseurl_source: declared
  description: The CAD Events API from Flock Safety — 7 operation(s) for cad events.
  name: Flock Safety CAD Events API
  phrasing_intents:
  - id: getCadEventsActive
    intent: List active CAD events
    question: Which CAD events are still open right now?
  - id: postCadEventsActive
    intent: Create or update CAD events and close stale ones
    question: How do I push new CAD events and close the ones I leave out?
  - id: getCadEventsByExternalId
    intent: Get a CAD event by external ID
    question: How do I look up one CAD event by its external ID?
  - id: getCadEvents
    intent: List CAD events in a time range
    question: How do I pull CAD events from a given start time?
  - id: postCadEvents
    intent: Create or update a CAD event
    question: How do I log a new CAD event or update an existing one?
  - id: postCadEventsByExternalIdClose
    intent: Close a CAD event
    question: How do I close an incident that's been resolved?
  - id: postCadEventsByExternalIdNarrative
    intent: Add a narrative to a CAD event
    question: How do I add a narrative entry to an existing incident?
  - id: postCadEventsByExternalIdOpen
    intent: Reopen a CAD event
    question: How do I reopen an incident that was closed by mistake?
  phrasing_ops: 9
  slug: flock-safety-cad-events-api
- baseURL: https://api.flocksafety.com/api/v3
  baseurl_source: declared
  description: The Custom Hotlists API from Flock Safety — 5 operation(s) for custom hotlists.
  name: Flock Safety Custom Hotlists API
  phrasing_intents:
  - id: deleteHotlistsByHotlistId
    intent: Delete a custom hotlist
    question: How do I remove a custom hotlist I no longer need?
  - id: getHotlistsByHotlistId
    intent: Get a custom hotlist
    question: How do I look up one custom hotlist by its ID?
  - id: putHotlistsByHotlistId
    intent: Replace a custom hotlist's entries
    question: How do I overwrite all the license plates in a hotlist?
  - id: getHotlistsByHotlistIdEntries
    intent: List a hotlist's entries
    question: Which license plates are in a hotlist?
  - id: getHotlists
    intent: List custom hotlists
    question: What custom hotlists exist in my organization?
  - id: postHotlists
    intent: Create a custom hotlist
    question: How do I create a new hotlist of license plates?
  - id: postHotlistsByHotlistIdEntriesAddBatch
    intent: Add a batch of entries to a hotlist
    question: How do I bulk add license plates to an existing hotlist?
  - id: postHotlistsByHotlistIdEntriesDeleteBatch
    intent: Remove a batch of entries from a hotlist
    question: How do I remove several license plates from a hotlist at once?
  phrasing_ops: 8
  slug: flock-safety-custom-hotlists-api
- baseURL: https://api.flocksafety.com/api/v3
  baseurl_source: declared
  description: The Devices API from Flock Safety — 3 operation(s) for devices.
  name: Flock Safety Devices API
  phrasing_intents:
  - id: getDevicesByDeviceId
    intent: Get one device
    question: What are the details of a specific Flock Safety device?
  - id: patchDevicesByDeviceId
    intent: Rename or update a device
    question: How do I rename a device or change its metadata?
  - id: getDevices
    intent: List devices
    question: Which devices does my organization have?
  - id: postDevices
    intent: Create a device
    question: How do I add a new device to my organization?
  - id: postDevicesByDeviceIdDecommission
    intent: Decommission a device
    question: How do I retire a device so it stops ingesting vehicle images?
  phrasing_ops: 5
  slug: flock-safety-devices-api
- baseURL: https://api.flocksafety.com/api/v3
  baseurl_source: declared
  description: The LPR Hotlist Alert Subscriptions API from Flock Safety — 2 operation(s) for lpr hotlist alert subscriptions.
  name: Flock Safety LPR Hotlist Alert Subscriptions API
  phrasing_intents:
  - id: deleteIntegrationsLprAlertsSubscriptionsById
    intent: Delete an LPR hotlist alert subscription
    question: How do I stop receiving hotlist alerts by removing a webhook subscription?
  - id: getIntegrationsLprAlertsSubscriptionsById
    intent: Get an LPR hotlist alert subscription
    question: What URL and credentials does one of my LPR hotlist alert subscriptions use?
  - id: getIntegrationsLprAlertsSubscriptions
    intent: List LPR hotlist alert subscriptions
    question: Which webhook subscriptions are set up to receive hotlist license plate alerts?
  - id: postIntegrationsLprAlertsSubscriptions
    intent: Create an LPR hotlist alert subscription
    question: How do I start receiving hotlist license plate alerts as webhooks?
  - id: putIntegrationsLprAlertsSubscriptions
    intent: Update an LPR hotlist alert subscription
    question: Can I change the callback URL or credentials of an existing hotlist alert subscription?
  phrasing_ops: 5
  slug: flock-safety-lpr-hotlist-alert-subscriptions-api
- baseURL: https://api.flocksafety.com/api/v3
  baseurl_source: declared
  description: The Plate Reads API from Flock Safety — 2 operation(s) for plate reads.
  name: Flock Safety Plate Reads API
  phrasing_intents:
  - id: getReadsLookupPageByPageId
    intent: View a page of plate read lookup results
    question: How do I see the next page of license plate read lookup results?
  - id: postReadsLookup
    intent: Look up license plate reads
    question: How do I find every license plate read for a specific plate number?
  phrasing_ops: 2
  slug: flock-safety-plate-reads-api
- baseURL: https://api.flocksafety.com/api/v3
  baseurl_source: declared
  description: The Tracked Subject Types API from Flock Safety — 2 operation(s) for tracked subject types.
  name: Flock Safety Tracked Subject Types API
  phrasing_intents:
  - id: deleteGeoTypesByTypeId
    intent: Delete a tracked subject type
    question: How do I stop tracking a subject type?
  - id: getGeoTypes
    intent: List tracked subject types
    question: Which subject types are currently tracked?
  - id: postGeoTypes
    intent: Register a tracked subject type
    question: How do I start tracking a new subject type?
  phrasing_ops: 3
  slug: flock-safety-tracked-subject-types-api
- baseURL: https://api.flocksafety.com/api/v3
  baseurl_source: declared
  description: The Tracked Subjects API from Flock Safety — 2 operation(s) for tracked subjects.
  name: Flock Safety Tracked Subjects API
  phrasing_intents:
  - id: deleteGeoSubjectsByExternalSubjectId
    intent: Disable a tracked subject
    question: How do I stop tracking a subject?
  - id: getGeoSubjectsByExternalSubjectId
    intent: Get a tracked subject's current location
    question: Where is a tracked subject right now?
  - id: getGeoSubjects
    intent: List tracked subjects' current locations
    question: Which tracked subjects are currently active?
  - id: putGeoSubjects
    intent: Add or update a tracked subject's location
    question: How do I add a new tracked subject?
  phrasing_ops: 4
  slug: flock-safety-tracked-subjects-api
- baseURL: https://api.flocksafety.com/api/v3
  baseurl_source: declared
  description: The Vehicle Images API from Flock Safety — 1 operation(s) for vehicle images.
  name: Flock Safety Vehicle Images API
  phrasing_intents:
  - id: postDevicesByDeviceIdImages
    intent: Upload a vehicle image for processing
    question: How do I upload a photo of a car that was caught on a Flock camera?
  phrasing_ops: 1
  slug: flock-safety-vehicle-images-api
- baseURL: https://api.flocksafety.com/api/v3
  baseurl_source: declared
  description: The OAuth2 API from Flock Safety — 1 operation(s) for oauth2.
  name: Flock Safety O Auth2 API
  phrasing_intents:
  - id: postOauthToken
    intent: Get an access token for the API
    question: How do I get an access token to call the Flock Safety API?
  phrasing_ops: 1
  slug: flock-safety-oauth2-api
artifact_total: 60
asyncapis:
- description: Real-time webhook that delivers Flock Safety LPR (license plate recognition) hotlist alert events. An alert fires when a plate captured by a Flock LPR camera (owned by, or shared within the First Resp
  name: Flock Safety LPR Hotlist Alerts Webhook
  slug: flock-safety-lpr-alerts-asyncapi
collections:
- collection_type: open
  name: Flock Safety API Platform (v3) Alerts API
  slug: open-flock-safety-alerts-api
- collection_type: open
  name: Flock Safety API Platform (v3) Alerts CAD Events API
  slug: open-flock-safety-cad-events-api
- collection_type: open
  name: Flock Safety API Platform (v3) Alerts Custom Hotlists API
  slug: open-flock-safety-custom-hotlists-api
- collection_type: open
  name: Flock Safety API Platform (v3) Alerts Devices API
  slug: open-flock-safety-devices-api
- collection_type: open
  name: Flock Safety API Platform (v3) Alerts LPR Hotlist Alert Subscriptions API
  slug: open-flock-safety-lpr-hotlist-alert-subscriptions-api
- collection_type: open
  name: Flock Safety API Platform (v3) Alerts OAuth2 API
  slug: open-flock-safety-oauth2-api
- collection_type: open
  name: Flock Safety API Platform (v3) Alerts Plate Reads API
  slug: open-flock-safety-plate-reads-api
- collection_type: open
  name: Flock Safety API Platform (v3) Alerts Tracked Subject Types API
  slug: open-flock-safety-tracked-subject-types-api
- collection_type: open
  name: Flock Safety API Platform (v3) Alerts Tracked Subjects API
  slug: open-flock-safety-tracked-subjects-api
- collection_type: open
  name: Flock Safety API Platform (v3) Alerts Vehicle Images API
  slug: open-flock-safety-vehicle-images-api
common:
- group: operate
  href: https://artifacts.apis.io/flock-safety/rate-limits/flock-safety-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flock-safety-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/flock-safety/sandbox/flock-safety-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/flock-safety-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/flock-safety/finops/flock-safety-finops.yml
  title: ''
  type: FinOps
  url: finops/flock-safety-finops.yml
- group: design
  href: https://artifacts.apis.io/flock-safety/rules/flock-safety-rules.yml
  title: ''
  type: Spectral
  url: rules/flock-safety-rules.yml
- group: design
  href: https://artifacts.apis.io/flock-safety/json-ld/flock-safety-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flock-safety-context.jsonld
- group: design
  href: https://artifacts.apis.io/flock-safety/vocabulary/flock-safety-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flock-safety-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://flocksafety.com/legal/vulnerability-disclosure-policy
- group: other
  href: https://artifacts.apis.io/flock-safety/hosts/flock-safety-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flock-safety-hosts.yml
- group: build
  href: https://artifacts.apis.io/flock-safety/integrations/flock-safety-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/flock-safety-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flock-safety/vendors/flock-safety-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flock-safety-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flock-safety/security/flock-safety-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flock-safety-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/flock-safety/plans/flock-safety-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flock-safety-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/flock-safety/capabilities/flock-safety-capability-edges.yml
  title: Flock Safety Business Capability Map
  type: CapabilityMap
  url: capabilities/flock-safety-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/flock-safety/overlays/flock-safety-api-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/flock-safety-api-platform-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/flock-safety/security/flock-safety-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flock-safety-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://flocksafety.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.flocksafety.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flocksafety.com/developer-hub/docs/flock-developer-platform-overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.flocksafety.com/developer-hub/reference/post_oauth-token
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.flocksafety.com/developer-hub/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://help.flocksafety.com/s/
- group: company
  title: ''
  type: Blog
  url: https://flocksafety.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flocksafety.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.flocksafety.com/developer-hub/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://flocksafety.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flocksafety.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flocksafety.com/legal/privacy-notice
- group: auth
  title: ''
  type: Compliance
  url: https://security.flocksafety.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Flock-Safety
- group: auth
  href: https://artifacts.apis.io/flock-safety/authentication/flock-safety-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flock-safety-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flock-safety/scopes/flock-safety-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flock-safety-scopes.yml
- group: design
  href: https://artifacts.apis.io/flock-safety/conventions/flock-safety-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flock-safety-conventions.yml
- group: design
  href: https://artifacts.apis.io/flock-safety/conventions/flock-safety-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/flock-safety-conventions.yml
- group: design
  href: https://artifacts.apis.io/flock-safety/errors/flock-safety-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flock-safety-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flock-safety/lifecycle/flock-safety-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flock-safety-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/flock-safety/lifecycle/flock-safety-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/flock-safety-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flock-safety/conformance/flock-safety-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flock-safety-conformance.yml
- group: design
  href: https://artifacts.apis.io/flock-safety/data-model/flock-safety-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flock-safety-data-model.yml
- group: agent
  href: https://artifacts.apis.io/flock-safety/mcp/flock-safety-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/flock-safety-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flock-safety/llms/flock-safety-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flock-safety-llms.txt
- group: auth
  href: https://artifacts.apis.io/flock-safety/security/flock-safety-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flock-safety-domain-security.yml
- group: docs
  href: https://artifacts.apis.io/flock-safety/asyncapi/flock-safety-lpr-alerts-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/flock-safety-lpr-alerts-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/flock-safety/asyncapi/flock-safety-lpr-alerts-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/flock-safety-lpr-alerts-asyncapi.yml
- group: operate
  href: https://artifacts.apis.io/flock-safety/changelog/flock-safety-changelog.yml
  title: Flock Safety Changelog (structured)
  type: ChangeLog
  url: changelog/flock-safety-changelog.yml
- group: agent
  href: https://artifacts.apis.io/flock-safety/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/flock-safety/agentic-access/flock-safety-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flock-safety-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/flock-safety/terms/flock-safety-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flock-safety-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flock-safety/privacy/flock-safety-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flock-safety-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flock-safety/eligibility/flock-safety-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flock-safety-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flock-safety/ai-preferences/flock-safety-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flock-safety-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flock-safety/data-license/flock-safety-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flock-safety-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: Docs site returns 302 redirects for OpenAPI files and no machine‑readable spec is available.
  evidence:
  - status: 302
    url: https://docs.flocksafety.com/openopenapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Flock Safety is a public safety technology company whose platform connects communities, businesses, and law enforcement through crime detection, investigation, and response tools built around license plate recognition (LPR) cameras, audio detection, video, and the FlockOS situational-awareness platform. Its v3 API Platform (api.flocksafety.com) lets approved customer organizations and third-party developers build "Flock Apps" that bring data in (register hardware as devices, ingest vehicle images for detection, push CAD events, alerts, and geolocation telemetry, manage custom hotlists) and connect Flock data out (retrieve devices, look up license plate reads, and subscribe to real-time LPR hotlist alert webhooks). The APIs use OAuth 2.0 with machine-level (client_credentials) and recommended user-level (authorization_code) flows, role-based access control, audit logging, and data-stewardship requirements.
finops:
- has_sources: true
  method: derived
  name: Flock Safety Finops
  primary_unit: ''
  service_category: ''
  slug: flock-safety-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flock-safety.png
json_schemas:
- name: CreateDeviceRequest
  property_count: 3
  slug: flock-safety-create-device-request
- name: CreateEntriesResponse
  property_count: 1
  slug: flock-safety-create-entries-response
- name: CreateHotlistEntriesRequest
  property_count: 1
  slug: flock-safety-create-hotlist-entries-request
- name: CreateHotlistRequest
  property_count: 2
  slug: flock-safety-create-hotlist-request
- name: CreateSubscriptionRequest
  property_count: 7
  slug: flock-safety-create-subscription-request
- name: Device
  property_count: 9
  slug: flock-safety-device
- name: Event
  property_count: 18
  slug: flock-safety-event
- name: EventsBody
  property_count: 1
  slug: flock-safety-events-body
- name: EventsResponse
  property_count: 1
  slug: flock-safety-events-response
- name: ExternalIdsBody
  property_count: 1
  slug: flock-safety-external-ids-body
- name: GenericAlert
  property_count: 11
  slug: flock-safety-generic-alert
- name: GetHotlistEntriesResponse
  property_count: 3
  slug: flock-safety-get-hotlist-entries-response
- name: Heartbeat
  property_count: 16
  slug: flock-safety-heartbeat
- name: Hotlist
  property_count: 3
  slug: flock-safety-hotlist
- name: ImageUpload
  property_count: 5
  slug: flock-safety-image-upload
- name: LookupRequest
  property_count: 11
  slug: flock-safety-lookup-request
- name: LookupResult
  property_count: 4
  slug: flock-safety-lookup-result
- name: NarrativeBody
  property_count: 1
  slug: flock-safety-narrative-body
- name: SubjectType
  property_count: 4
  slug: flock-safety-subject-type
- name: Subscription
  property_count: 10
  slug: flock-safety-subscription
- name: UpdateDeviceRequest
  property_count: 3
  slug: flock-safety-update-device-request
- name: UpdateHotlistRequest
  property_count: 2
  slug: flock-safety-update-hotlist-request
- name: UpdateSubscriptionRequest
  property_count: 8
  slug: flock-safety-update-subscription-request
jsonld:
- class_count: 46
  name: Flock Safety Context
  property_count: 116
  slug: flock-safety-context
layout: provider
modified: '2026-07-19'
name: Flock Safety
nav: Providers
network: true
overview: 'Flock Safety publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Alerts API, CAD Events API, Custom Hotlists API, and 7 more. Tagged areas include Company, American Dynamism, Public Safety, Law Enforcement, and License Plate Recognition.


  The Flock Safety catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Flock Safety''s developer surface includes sandbox, documentation, API reference, getting-started guide, support, engineering blog, changelog, and 44 more developer resources.'
plans:
- name: Flock Safety Plans Pricing
  plan_count: 0
  slug: flock-safety-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 20
  name: Flock Safety Rate Limits
  slug: flock-safety-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Flock Safety API Rules
  rule_count: 64
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 9
  slug: flock-safety-rules
scopes:
- name: Flock Safety Scopes
  scope_count: 5
  slug: flock-safety-scopes
  summary_line: 5 scopes · clientCredentials
score:
  band: exemplar
  composite: 68.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 61.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.15
  coverage:
    artifact_dirs: 49
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 61.0
    discoverability: 73.2
    operational_transparency: 85.7
  previous_composite: 68.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/flock-safety/flock-safety-2026-07-25T214812.png
security:
- kind: authentication
  name: Flock Safety Authentication
  slug: flock-safety-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Flock Safety Domain Security
  slug: flock-safety-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Flock Safety Vulnerability Disclosure
  slug: flock-safety-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Flock Safety Trust Center
  slug: flock-safety-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018
skill_count: 5
skills:
- name: get-a-flock-safety-api-access-token
  slug: flock-safety-authenticate
  url: https://artifacts.apis.io/flock-safety/skills/flock-safety-authenticate.md
- name: create-a-custom-hotlist-and-add-plate-entries
  slug: flock-safety-manage-custom-hotlist
  url: https://artifacts.apis.io/flock-safety/skills/flock-safety-manage-custom-hotlist.md
- name: look-up-license-plate-reads
  slug: flock-safety-plate-lookup
  url: https://artifacts.apis.io/flock-safety/skills/flock-safety-plate-lookup.md
- name: upsert-a-cad-event-and-append-a-narrative
  slug: flock-safety-push-cad-event
  url: https://artifacts.apis.io/flock-safety/skills/flock-safety-push-cad-event.md
- name: subscribe-to-real-time-lpr-hotlist-alert-webhooks
  slug: flock-safety-subscribe-lpr-alerts
  url: https://artifacts.apis.io/flock-safety/skills/flock-safety-subscribe-lpr-alerts.md
slug: flock-safety
tags:
- Company
- American Dynamism
- Public Safety
- Law Enforcement
- License Plate Recognition
- LPR
- Physical Security
- Surveillance
- Computer Vision
- Webhook
- Geolocation
- CAD
website: https://flocksafety.com
---
