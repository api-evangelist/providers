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
    agent_skills: platform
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 2
  name: Greply Agentic Access
  operation_count: 90
  slug: streem-com-agentic-access
  summary_line: 90 operations · 51 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.prod-us.streem.cloud
  baseurl_source: declared
  description: The companies API from Greply — 29 operation(s) for companies.
  name: Greply Companies API
  slug: streem-com-companies-api
- baseURL: https://api.prod-us.streem.cloud
  baseurl_source: declared
  description: The groups API from Greply — 16 operation(s) for groups.
  name: Greply Groups API
  slug: streem-com-groups-api
- baseURL: https://api.prod-us.streem.cloud
  baseurl_source: declared
  description: The images API from Greply — 1 operation(s) for images.
  name: Greply Images API
  slug: streem-com-images-api
- baseURL: https://api.prod-us.streem.cloud
  baseurl_source: declared
  description: The rooms API from Greply — 20 operation(s) for rooms.
  name: Greply Rooms API
  slug: streem-com-rooms-api
- baseURL: https://api.prod-us.streem.cloud
  baseurl_source: declared
  description: The users API from Greply — 6 operation(s) for users.
  name: Greply Users API
  slug: streem-com-users-api
- baseURL: https://api.prod-us.streem.cloud
  baseurl_source: declared
  description: The webhooks API from Greply — 5 operation(s) for webhooks.
  name: Greply Webhooks API
  slug: streem-com-webhooks-api
artifact_total: 36
asyncapis:
- description: ''
  name: Streem Com Webhooks
  slug: streem-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/streem-com/capabilities/streem-com-capability-edges.yml
  title: Greply Business Capability Map
  type: CapabilityMap
  url: capabilities/streem-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/streem-com/vendors/streem-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/streem-com-vendors.yml
- group: agent
  href: https://artifacts.apis.io/streem-com/agentic-access/streem-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/streem-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/streem-com/rules/streem-com-rules.yml
  title: ''
  type: Spectral
  url: rules/streem-com-rules.yml
- group: design
  href: https://artifacts.apis.io/streem-com/json-ld/streem-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/streem-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/streem-com/vocabulary/streem-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/streem-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/streem-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/streem-com/asyncapi/streem-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/streem-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/streem-com/data-model/streem-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/streem-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/streem-com/conventions/streem-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/streem-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/streem-com/errors/streem-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/streem-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/streem-com/conformance/streem-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/streem-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/streem-com/llms/streem-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/streem-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/streem-com/well-known/streem-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/streem-com-www-security.txt
- group: agent
  href: https://artifacts.apis.io/streem-com/well-known/streem-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/streem-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/streem-com/hosts/streem-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/streem-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/streem-com/packages/streem-com-packages.yml
  title: ''
  type: SDKs
  url: packages/streem-com-packages.yml
- group: build
  href: https://artifacts.apis.io/streem-com/packages/streem-com-packages.yml
  title: ''
  type: Packages
  url: packages/streem-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.frontdoorhome.com/terms-of-use/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.streem.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.streem.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.streem.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/streem
- group: auth
  href: https://artifacts.apis.io/streem-com/authentication/streem-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/streem-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/streem-com/security/streem-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streem-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://streem.com
created: '2026-10-21'
description: Greply, operating under the Streem brand, provides a platform that aggregates and analyzes streaming data for businesses, delivering real‑time insights and automated decision‑making via a robust API. It integrates multiple data sources, offers customizable dashboards, and focuses on scalability, security, and ease of integration. Backed by 500 Global, Greply aims to simplify complex data workflows for enterprises across various industries.
image: https://2qz9b4rx.media.zesty.site/20-FD-0425_-_RUSH_FTDR_website_open_graph_image_FINAL.jpg?width=1200&height=630&fit=crop
json_schemas:
- name: streem.api.AcceptExternalAudioRequest
  property_count: 3
  slug: streem-com-streem-api-accept-external-audio-request
- name: streem.api.AcceptExternalAudioResponse
  property_count: 1
  slug: streem-com-streem-api-accept-external-audio-response
- name: streem.api.CreateCompanyRoomOutcomeConfigRequest
  property_count: 4
  slug: streem-com-streem-api-create-company-room-outcome-config-request
- name: streem.api.CreateCompanyUserRequest
  property_count: 5
  slug: streem-com-streem-api-create-company-user-request
- name: streem.api.CreateCompanyUserResponse
  property_count: 1
  slug: streem-com-streem-api-create-company-user-response
- name: streem.api.CreateGroupReservationRequest
  property_count: 11
  slug: streem-com-streem-api-create-group-reservation-request
- name: streem.api.CreateRoomShareTokenRequest
  property_count: 2
  slug: streem-com-streem-api-create-room-share-token-request
- name: streem.api.CreateWebhookRequest
  property_count: 7
  slug: streem-com-streem-api-create-webhook-request
- name: streem.api.GetUserByExternalUserIdResponse
  property_count: 2
  slug: streem-com-streem-api-get-user-by-external-user-id-response
- name: streem.api.ListGroupAvailabilityRequest
  property_count: 5
  slug: streem-com-streem-api-list-group-availability-request
- name: streem.api.ListRoomsResponse
  property_count: 3
  slug: streem-com-streem-api-list-rooms-response
- name: streem.api.RunImageDetectorRequest
  property_count: 2
  slug: streem-com-streem-api-run-image-detector-request
- name: streem.api.RunImageDetectorResponse
  property_count: 1
  slug: streem-com-streem-api-run-image-detector-response
- name: streem.api.UpdateRoomNoteRequest
  property_count: 2
  slug: streem-com-streem-api-update-room-note-request
- name: streem.api.UpdateStreemshotNoteRequest
  property_count: 2
  slug: streem-com-streem-api-update-streemshot-note-request
- name: streem.api.UpdateUserAvailabilityRequest
  property_count: 1
  slug: streem-com-streem-api-update-user-availability-request
- name: streem.api.UpdateUserAvailabilityResponse
  property_count: 1
  slug: streem-com-streem-api-update-user-availability-response
- name: streem.api.UpdateUserRequest
  property_count: 5
  slug: streem-com-streem-api-update-user-request
- name: streem.api.UpdateWebhookRequest
  property_count: 7
  slug: streem-com-streem-api-update-webhook-request
- name: streem.internal.api.SaveGroupAverageCallLengthRequest
  property_count: 4
  slug: streem-com-streem-internal-api-save-group-average-call-length-request
jsonld:
- class_count: 120
  name: Streem Com Context
  property_count: 280
  slug: streem-com-context
layout: provider
modified: '2026-10-21'
name: Greply
nav: Providers
network: true
overview: 'Greply publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Companies API, Groups API, Images API, and 3 more. Tagged areas include Company, Data Analytics, Real-Time, API Platform, and Streaming.


  The Greply catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Greply''s developer surface includes API reference, getting-started guide, documentation, authentication, and 22 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Greply API Rules
  rule_count: 13
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 2
  slug: streem-com-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.14
  coverage:
    artifact_dirs: 29
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 80.3
    developer_ergonomics: 39.0
    discoverability: 83.9
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/streem-com/streem-com-2026-11-03T143922.png
security:
- kind: authentication
  name: Greply Authentication
  slug: streem-com-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Greply Domain Security
  slug: streem-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: streem-com-create-and-activate-user
  slug: streem-com-create-and-activate-user
  url: https://artifacts.apis.io/streem-com/skills/streem-com-create-and-activate-user.md
- name: streem-com-create-company-and-api-key
  slug: streem-com-create-company-and-api-key
  url: https://artifacts.apis.io/streem-com/skills/streem-com-create-company-and-api-key.md
- name: streem-com-create-group-and-add-users
  slug: streem-com-create-group-and-add-users
  url: https://artifacts.apis.io/streem-com/skills/streem-com-create-group-and-add-users.md
- name: streem-com-manage-room-share-tokens
  slug: streem-com-manage-room-share-tokens
  url: https://artifacts.apis.io/streem-com/skills/streem-com-manage-room-share-tokens.md
slug: streem-com
tags:
- Company
- Data Analytics
- Real-Time
- API Platform
- Streaming
website: https://streem.com
---
