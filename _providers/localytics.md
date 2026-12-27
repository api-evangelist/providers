---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Localytics Agentic Access
  operation_count: 18
  slug: localytics-agentic-access
  summary_line: 18 operations · 9 acting
api_count: 2
apis:
- baseURL: https://dashboard.localytics.com/api/v6
  baseurl_source: declared
  description: Requests relating to audiences
  name: Localytics Audiences API
  phrasing_intents:
  - id: createAudiences
    intent: Create an audience
    question: How do I build a new audience from profile and behavior rules?
  - id: ListAudiences
    intent: List audiences in an app
    question: Which audiences have I defined for my app?
  - id: AudienceSegmentation
    intent: Estimate an audience's size
    question: How many users would a given audience reach?
  - id: GetAudienceSegmentationCount
    intent: Get an audience's segmentation metrics
    question: How many users have seen my app in the last 30 days?
  - id: editAudiences
    intent: Edit an existing audience
    question: Can I change the name or rules of an audience I already created?
  - id: DeleteAudience
    intent: Delete an audience
    question: How do I remove an audience I no longer use?
  phrasing_ops: 6
  slug: localytics-audiences-api
- baseURL: https://dashboard.localytics.com/api/v6
  baseurl_source: declared
  description: Requests relating to all channel campaigns
  name: Localytics Campaigns API
  phrasing_intents:
  - id: ListCampaigns
    intent: List an app's campaigns
    question: Which campaigns are set up for my app?
  - id: SearchCampaigns
    intent: Search campaigns by keyword
    question: How do I find a campaign by name or ID?
  phrasing_ops: 2
  slug: localytics-campaigns-api
- baseURL: https://dashboard.localytics.com/api/v6
  baseurl_source: declared
  description: Requests relating to push-channel campaigns
  name: Localytics Push Campaigns API
  phrasing_intents:
  - id: CreatePushCampaign
    intent: Create a push campaign
    question: How do I send a push notification to an audience in Localytics?
  - id: GetPushCampaign
    intent: Get a push campaign's details
    question: What audiences and creatives are in a push campaign?
  - id: DeletePushCampaign
    intent: Delete a push campaign
    question: How do I permanently delete a push campaign?
  - id: editPushCampaign
    intent: Edit a push campaign
    question: How do I change the goal or creatives of an existing push campaign?
  - id: ArchivePushCampaign
    intent: Archive a push campaign
    question: How do I archive a push campaign instead of deleting it?
  phrasing_ops: 5
  slug: localytics-push-campaigns-api
- description: HAL+JSON reporting and analytics API. Run queries over apps, events, sessions, users, profiles and attribution data with metrics, dimensions and conditions; the service root at https://api.localytics.
  name: Localytics Query API
  slug: localytics-query-api
- description: Read, create, update and delete user profile attributes used for targeting and segmentation, addressed by customer_id at the org, app or customer scope. No machine-readable specification is published.
  name: Localytics Profile API
  slug: localytics-profile-api
- description: Server-side event ingestion for in-app activity that completes off-device (purchases, fulfilment, backend conversions). Accepts JSON or gzipped JSON up to 256 KB per POST, validated against a publishe
  name: Localytics Events API
  slug: localytics-events-api
- description: Bulk export of audiences, profiles and raw analytics logs. Requests return a 302 redirect to a generated export file; audiences must be enabled for export in the dashboard first. No machine-readable s
  name: Localytics Export APIs
  slug: localytics-export-apis
- description: Bulk import of user profiles and audience lists built in external systems (CRM, marketing cloud) into Localytics for targeting and campaign use, with an asynchronous status endpoint per import job. No
  name: Localytics Import APIs
  slug: localytics-import-apis
- description: Point-of-interest sync for location-triggered messaging — upload and manage the geofence/POI set an app monitors. Rate limited to 20 requests per hour and 50 per day per app. No machine-readable speci
  name: Localytics Places API
  slug: localytics-places-api
- baseURL: https://dashboard.localytics.com/api/v6
  baseurl_source: declared
  description: Health and documentation endpoints
  name: Localytics Meta API
  phrasing_intents:
  - id: getRoot
    intent: Check the API is up
    question: Is the Localytics transactional push API up right now?
  - id: postV1Test
    intent: Send a test ping to the API
    question: How do I send a test ping to the transactional push API?
  - id: getSwaggerJson
    intent: Get the OpenAPI document
    question: Where is the OpenAPI document for the transactional push API?
  - id: getDocs
    intent: Open the interactive API docs
    question: How do I open the interactive Swagger UI for the transactional push API?
  phrasing_ops: 4
  slug: localytics-meta-api
- baseURL: https://dashboard.localytics.com/api/v6
  baseurl_source: declared
  description: Transactional push send endpoints
  name: Localytics Push API
  phrasing_intents:
  - id: postV2PushByAppId
    intent: Send a transactional push batch
    question: How do I send a one-off transactional push to a batch of users?
  phrasing_ops: 1
  slug: localytics-push-api
artifact_total: 26
collections:
- collection_type: open
  name: Localytics Campaigns And Audience Audiences API
  slug: open-localytics-audiences-api
- collection_type: open
  name: Localytics And Audience Audiences Campaigns API
  slug: open-localytics-campaigns-api
- collection_type: open
  name: Localytics Campaigns And Audience Audiences Push Campaigns API
  slug: open-localytics-push-campaigns-api
common:
- group: other
  href: https://artifacts.apis.io/localytics/capabilities/localytics-capability-edges.yml
  title: Localytics Business Capability Map
  type: CapabilityMap
  url: capabilities/localytics-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/localytics/skills/localytics-send-transactional-push.md
  title: ''
  type: AgentSkill
  url: skills/localytics-send-transactional-push.md
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.localytics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.localytics.com/dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.localytics.com/campaigns_audiences_api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.localytics.com/docs/resources/developer-documentation
- group: operate
  title: ''
  type: Support
  url: https://www.localytics.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.localytics.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.localytics.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.localytics.com/terms
- group: docs
  href: https://artifacts.apis.io/localytics/openapi/_original/localytics-campaigns-audiences-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/localytics-campaigns-audiences-openapi.yml
- group: other
  href: https://artifacts.apis.io/localytics/overlays/localytics-campaigns-audiences-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/localytics-campaigns-audiences-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/localytics/authentication/localytics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/localytics-authentication.yml
- group: design
  href: https://artifacts.apis.io/localytics/conventions/localytics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/localytics-conventions.yml
- group: design
  href: https://artifacts.apis.io/localytics/conventions/localytics-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/localytics-conventions.yml
- group: design
  href: https://artifacts.apis.io/localytics/errors/localytics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/localytics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/localytics/lifecycle/localytics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/localytics-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/localytics/rate-limits/localytics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/localytics-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/localytics/conformance/localytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/localytics-conformance.yml
- group: design
  href: https://artifacts.apis.io/localytics/data-model/localytics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/localytics-data-model.yml
- group: build
  href: https://artifacts.apis.io/localytics/packages/localytics-packages.yml
  title: ''
  type: Packages
  url: packages/localytics-packages.yml
- group: build
  href: https://artifacts.apis.io/localytics/packages/localytics-packages.yml
  title: ''
  type: SDKs
  url: packages/localytics-packages.yml
- group: agent
  href: https://artifacts.apis.io/localytics/llms/localytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/localytics-llms.txt
- group: agent
  href: https://artifacts.apis.io/localytics/mcp/localytics-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/localytics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/localytics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/localytics/agentic-access/localytics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/localytics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/localytics/security/localytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/localytics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.localytics.com/
- group: docs
  href: https://artifacts.apis.io/localytics/openapi/_original/localytics-transactional-push-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/localytics-transactional-push-openapi.json
- group: other
  href: https://artifacts.apis.io/localytics/overlays/localytics-transactional-push-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/localytics-transactional-push-overlay.yaml
- group: other
  href: https://artifacts.apis.io/localytics/grpc/localytics-push.proto
  title: ''
  type: Protobuf
  url: grpc/localytics-push.proto
- group: docs
  href: https://artifacts.apis.io/localytics/json-schema/localytics-events-api-v1-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/localytics-events-api-v1-schema.json
- group: build
  href: https://artifacts.apis.io/localytics/mcp/localytics-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/localytics-tool-crosswalk.yml
- group: operate
  href: https://artifacts.apis.io/localytics/changelog/localytics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/localytics-changelog.yml
- group: start
  href: https://artifacts.apis.io/localytics/sandbox/localytics-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/localytics-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/localytics/plans/localytics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/localytics-plans-pricing.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.localytics.com/
- group: auth
  href: https://artifacts.apis.io/localytics/security/localytics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/localytics-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.localytics.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/localytics
- group: start
  title: ''
  type: Login
  url: https://dashboard.localytics.com/login
- group: commercial
  href: https://artifacts.apis.io/localytics/terms/localytics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/localytics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/localytics/privacy/localytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/localytics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/localytics/eligibility/localytics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/localytics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/localytics/data-license/localytics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/localytics-data-license.yml
created: '2026-07-17'
description: 'Localytics is a mobile analytics and customer-engagement platform that turns the behavioral signals a mobile app already produces into real-time analytics and personalized, data-driven campaigns across push notifications, in-app messages, and inbox messaging. It serves product, marketing, and engineering teams with segmentation, audience building, and campaign management. Its developer surface is broad but unevenly specified: two real OpenAPI 3.0.3 documents (a Campaigns & Audience API and a Transactional Push API served live at messaging.localytics.com/swagger.json), an MIT-licensed proto3 definition for a bidirectional streaming gRPC push service, and a published JSON Schema for Events API requests — alongside six further production REST APIs (Query/Reporting in HAL+JSON, Profile, Events, Exports, Imports, Places) that are documented only in prose. Everything authenticates with one organization-level API key and secret over HTTP Basic; there is no OAuth, no scopes and no
  rate-limit response headers anywhere. First-party SDKs cover iOS, Android, Web, Maui, Flutter, React Native, tvOS, Xamarin, Unity, Cordova and Windows. Localytics is an Upland Software product.'
finops:
- has_sources: true
  method: derived
  name: Localytics Finops
  primary_unit: ''
  service_category: ''
  slug: localytics-finops
  template: true
image: https://localytics.com/og-image.png
json_schemas:
- name: Events API Request V1
  property_count: 8
  slug: localytics-events-api-v1
layout: provider
modified: '2026-08-13'
name: Localytics
nav: Providers
network: true
overview: 'Localytics publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Audiences API, Campaigns API, Push Campaigns API, and 8 more. Tagged areas include Company, MarTech, Mobile Analytics, Push Notifications, and Customer Engagement.


  The Localytics catalog on APIs.io includes 1 Spectral governance ruleset.


  Localytics'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, changelog, and 38 more developer resources.'
plans:
- name: Localytics Plans Pricing
  plan_count: 0
  slug: localytics-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Localytics Rate Limits
  slug: localytics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Localytics API Rules
  rule_count: 47
  severity_counts:
    error: 38
    hint: 0
    info: 4
    warn: 5
  slug: localytics-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.64
  coverage:
    artifact_dirs: 40
    catalog_earned: 46.9
    catalog_earned_first_party: 0.0
    catalog_gap: 68.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 54.7
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 60.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/localytics/localytics-2026-07-25T225426.png
security:
- kind: authentication
  name: Localytics Authentication
  slug: localytics-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Localytics Domain Security
  slug: localytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Localytics Vulnerability Disclosure
  slug: localytics-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: Build a Localytics audience and size it
  slug: localytics-build-audience
  url: https://artifacts.apis.io/localytics/skills/localytics-build-audience.md
- name: Create and manage a Localytics push campaign
  slug: localytics-create-push-campaign
  url: https://artifacts.apis.io/localytics/skills/localytics-create-push-campaign.md
- name: Send a Localytics transactional push
  slug: localytics-send-transactional-push
  url: https://artifacts.apis.io/localytics/skills/localytics-send-transactional-push.md
slug: localytics
tags:
- Company
- MarTech
- Mobile Analytics
- Push Notifications
- Customer Engagement
- Marketing Automation
- Mobile
- Segmentation
- Audiences
- Event Ingestion
- gRPC
website: https://www.localytics.com/
---
