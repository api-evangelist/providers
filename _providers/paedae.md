---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - '{''url'': ''https://www.gimbal.com'', ''status'': 301, ''note'': ''declared website redirects to https://infillion.com/ — a different registrable domain (gimbal.com -> infillion.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://manager.gimbal.com/api
  baseurl_source: declared
  description: The Applications API from Paedae — 5 operation(s) for applications.
  name: Paedae Applications API
  phrasing_intents:
  - id: listApplications
    intent: List applications
    question: Which applications exist on my Gimbal account?
  - id: createApplication
    intent: Create an application
    question: How do I create a new application for my account?
  - id: getApplication
    intent: Get an application and its configuration
    question: What configuration does a particular application have?
  - id: updateApplication
    intent: Update an application
    question: How do I change the settings of an existing application?
  - id: deleteApplication
    intent: Delete an application (support required)
    question: How do I delete an application?
  phrasing_ops: 5
  slug: paedae-applications-api
- baseURL: https://manager.gimbal.com/api
  baseurl_source: declared
  description: The Beacon Configurations API from Paedae — 5 operation(s) for beacon configurations.
  name: Paedae Beacon Configurations API
  phrasing_intents:
  - id: listBeaconConfigurations
    intent: List beacon configurations
    question: Which beacon configurations exist for my beacons?
  - id: createBeaconConfiguration
    intent: Create a beacon configuration
    question: How do I create a configuration for a beacon?
  - id: getBeaconConfigurationById
    intent: Get a beacon configuration
    question: What are the settings of one beacon configuration?
  - id: updateBeaconConfiguration
    intent: Update a beacon configuration
    question: How do I change an existing beacon configuration?
  - id: deleteBeaconConfiguration
    intent: Delete a beacon configuration
    question: How do I remove a beacon configuration?
  phrasing_ops: 5
  slug: paedae-beacon-configurations-api
- baseURL: https://manager.gimbal.com/api
  baseurl_source: declared
  description: The Beacons API from Paedae — 9 operation(s) for beacons.
  name: Paedae Beacons API
  phrasing_intents:
  - id: listBeacons
    intent: List beacons
    question: Which beacons are in my Gimbal account?
  - id: activateBeacon
    intent: Activate a beacon
    question: How do I turn on a beacon so it starts broadcasting?
  - id: getBeacon
    intent: Get a beacon by factory ID
    question: What is the factory ID of a beacon I already have?
  - id: updateBeacon
    intent: Update a beacon's metadata
    question: Can I change the metadata of an existing beacon?
  - id: deactivateBeacon
    intent: Deactivate a beacon
    question: How do I stop a beacon from broadcasting?
  - id: getBeaconConfiguration
    intent: Get a beacon's configuration
    question: What is the current configuration of a beacon?
  - id: getBeaconTags
    intent: List a beacon's tags
    question: Which tags are applied to a beacon?
  - id: createBeaconTags
    intent: Add tags to a beacon
    question: How do I tag a beacon for filtering?
  phrasing_ops: 9
  slug: paedae-beacons-api
- baseURL: https://manager.gimbal.com/api
  baseurl_source: declared
  description: The Communications API from Paedae — 16 operation(s) for communications.
  name: Paedae Communications API
  phrasing_intents:
  - id: listCommunications
    intent: List communications
    question: What notifications and triggers are set up in Gimbal?
  - id: createCommunication
    intent: Create a communication
    question: How do I set up a new notification or trigger?
  - id: getCommunication
    intent: Get a communication
    question: What are the details of one communication?
  - id: updateCommunication
    intent: Update a communication
    question: Can I change an existing notification or trigger?
  - id: deleteCommunication
    intent: Delete a communication
    question: How do I remove a notification or trigger?
  - id: publishCommunication
    intent: Publish a communication
    question: How do I go live with a notification?
  - id: stopCommunication
    intent: Stop a communication
    question: How do I pause a notification or trigger?
  - id: getCommunicationNotification
    intent: Get a communication's notification
    question: What message does a communication send?
  phrasing_ops: 16
  slug: paedae-communications-api
- baseURL: https://manager.gimbal.com/api
  baseurl_source: declared
  description: The Places API from Paedae — 5 operation(s) for places.
  name: Paedae Places API
  phrasing_intents:
  - id: listPlaces
    intent: List places
    question: Which places have I set up in Gimbal?
  - id: createPlace
    intent: Create a place with a geofence or beacons
    question: How do I add a new place with a geofence?
  - id: getPlace
    intent: Get a place's details
    question: What are the details of one place?
  - id: updatePlace
    intent: Update a place
    question: Can I change the geofence of an existing place?
  - id: deletePlace
    intent: Delete a place
    question: How do I remove a place?
  phrasing_ops: 5
  slug: paedae-places-api
artifact_total: 21
asyncapis:
- description: ''
  name: Paedae Webhooks
  slug: paedae-webhooks
collections:
- collection_type: open
  name: Gimbal REST Applications API
  slug: open-paedae-applications-api
- collection_type: open
  name: Gimbal REST Applications Beacon Configurations API
  slug: open-paedae-beacon-configurations-api
- collection_type: open
  name: Gimbal REST Applications Beacons API
  slug: open-paedae-beacons-api
- collection_type: open
  name: Gimbal REST Applications Communications API
  slug: open-paedae-communications-api
- collection_type: open
  name: Gimbal REST Applications Places API
  slug: open-paedae-places-api
common:
- group: agent
  href: https://artifacts.apis.io/paedae/mcp/paedae-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/paedae-mcp.yml
- group: auth
  href: https://artifacts.apis.io/paedae/security/paedae-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paedae-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/paedae/scopes/paedae-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/paedae-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.gimbal.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.gimbal.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gimbal.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gimbal.com/rest.html
- group: start
  title: ''
  type: Portal
  url: https://manager.gimbal.com
- group: start
  title: ''
  type: SignUp
  url: https://manager.gimbal.com
- group: operate
  title: ''
  type: Support
  url: https://support.gimbal.com/hc/en-us/
- group: operate
  title: ''
  type: StatusPage
  url: http://status.gimbal.com
- group: build
  href: https://artifacts.apis.io/paedae/packages/paedae-packages.yml
  title: ''
  type: Packages
  url: packages/paedae-packages.yml
- group: build
  href: https://artifacts.apis.io/paedae/packages/paedae-packages.yml
  title: ''
  type: SDKs
  url: packages/paedae-packages.yml
- group: design
  href: https://artifacts.apis.io/paedae/lifecycle/paedae-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paedae-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/paedae/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/paedae/well-known/paedae-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paedae-well-known.yml
- group: build
  href: https://artifacts.apis.io/paedae/mcp/paedae-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/paedae-tool-crosswalk.yml
- group: operate
  href: https://artifacts.apis.io/paedae/changelog/paedae-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/paedae-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/paedae/plans/paedae-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paedae-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paedae/rate-limits/paedae-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paedae-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/paedae/llms/paedae-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paedae-llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gimbalinc
- group: company
  title: ''
  type: Blog
  url: https://infillion.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infillion.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infillion.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/paedae/terms/paedae-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paedae-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paedae/eligibility/paedae-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paedae-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/paedae/data-license/paedae-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paedae-data-license.yml
created: '2026-07-17'
description: Paedae is the company behind the Gimbal proximity and location platform (a 500 Global portfolio company; paedae.com now redirects to gimbal.com, operated under Infillion). Gimbal provides beacons, geofencing, and a proximity SDK for iOS and Android, plus a Gimbal Manager REST API to manage applications, places, beacons, beacon configurations, and location-triggered communications. Beacon sighting events (Arrived/Departed/Sighted) are delivered via HTTP callbacks. This profile was enriched from the live Gimbal developer surface at docs.gimbal.com and manager.gimbal.com.
finops:
- has_sources: true
  method: derived
  name: Paedae Finops
  primary_unit: ''
  service_category: ''
  slug: paedae-finops
  template: true
image: https://raw.githubusercontent.com/api-evangelist/paedae/refs/heads/main/apis.yml
layout: provider
modified: '2026-08-13'
name: Paedae
nav: Providers
network: true
overview: 'Paedae publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Applications API, Beacon Configurations API, Beacons API, and 2 more. Tagged areas include Company, Proximity, Location, Beacons, and Geofencing.


  The Paedae catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Paedae''s developer surface includes documentation, API reference, developer portal, signup flow, support, changelog, engineering blog, and 21 more developer resources.'
plans:
- name: Paedae Plans Pricing
  plan_count: 0
  slug: paedae-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Paedae Rate Limits
  slug: paedae-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Paedae API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: paedae-rules
scopes:
- name: Paedae Scopes
  scope_count: 0
  slug: paedae-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.74
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 30.9
    contract_governance: 31.8
    contract_quality: 57.4
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 48.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paedae/paedae-2026-08-07T191301.png
security:
- kind: authentication
  name: Paedae Authentication
  slug: paedae-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Paedae Domain Security
  slug: paedae-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: paedae-manage-places
  slug: paedae-manage-places
  url: https://artifacts.apis.io/paedae/skills/paedae-manage-places.md
- name: paedae-page-through-inventory
  slug: paedae-page-through-inventory
  url: https://artifacts.apis.io/paedae/skills/paedae-page-through-inventory.md
- name: paedae-run-communication
  slug: paedae-run-communication
  url: https://artifacts.apis.io/paedae/skills/paedae-run-communication.md
slug: paedae
tags:
- Company
- Proximity
- Location
- Beacons
- Geofencing
- Mobile SDK
- Advertising
- Marketing
website: https://www.gimbal.com
---
