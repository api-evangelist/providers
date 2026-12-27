---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Skydio Agentic Access
  operation_count: 3
  slug: skydio-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: The Skydio Cloud API is an HTTP-based REST API with JSON request and response bodies that lets developers manage Skydio drone fleets programmatically. It covers vehicles, docks, controllers, batteries
  name: Skydio Cloud API
  slug: skydio-cloud-api
- description: Real-time command and control interface for the Skydio X10D using MAVLink/RAS-A, enabling integration with ground control stations and third-party autonomy stacks. Access is gated through Skydio Suppo
  name: Skydio Control & Telemetry ICD
  slug: skydio-control-telemetry-icd
- description: Android Intent API for the X10D Controller that lets third-party Android applications running on the controller receive information from the Skydio flight stack.
  name: Skydio Android Intent API
  slug: skydio-android-intent-api
- description: Mechanical, electrical, and power interface specification for building custom attachments and payloads for the Skydio X10 and X10D platforms. Access requires a request through Skydio.
  name: Skydio Attachment ICD
  slug: skydio-attachment-icd
- baseURL: https://api.skydio.com/api/v0
  baseurl_source: spec
  description: Retrieve flights and flight metadata.
  name: Skydio Flights API
  slug: skydio-flights-api
- baseURL: https://api.skydio.com/api/v0
  baseurl_source: spec
  description: Create or update markers (incidents).
  name: Skydio Markers API
  slug: skydio-markers-api
- baseURL: https://api.skydio.com/api/v0
  baseurl_source: spec
  description: Manage vehicles in your Skydio Cloud organization.
  name: Skydio Vehicles API
  slug: skydio-vehicles-api
artifact_total: 19
asyncapis:
- description: ''
  name: Skydio Webhooks
  slug: skydio-webhooks
collections:
- collection_type: open
  name: Skydio Cloud Flights API
  slug: open-skydio-flights-api
- collection_type: open
  name: Skydio Cloud Flights Markers API
  slug: open-skydio-markers-api
- collection_type: open
  name: Skydio Cloud Flights Vehicles API
  slug: open-skydio-vehicles-api
- collection_type: open
  name: Skydio Cloud API
  slug: open-skydio
common:
- group: design
  href: https://artifacts.apis.io/skydio/rules/skydio-rules.yml
  title: ''
  type: Spectral
  url: rules/skydio-rules.yml
- group: design
  href: https://artifacts.apis.io/skydio/vocabulary/skydio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skydio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/skydio/asyncapi/skydio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/skydio-webhooks.yml
- group: design
  href: https://artifacts.apis.io/skydio/conventions/skydio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skydio-conventions.yml
- group: design
  href: https://artifacts.apis.io/skydio/conformance/skydio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skydio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skydio/llms/skydio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skydio-llms.txt
- group: auth
  href: https://artifacts.apis.io/skydio/well-known/skydio-live-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skydio-live-security.txt
- group: agent
  href: https://artifacts.apis.io/skydio/well-known/skydio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skydio-well-known.yml
- group: other
  href: https://artifacts.apis.io/skydio/hosts/skydio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skydio-hosts.yml
- group: build
  href: https://artifacts.apis.io/skydio/integrations/skydio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skydio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skydio/vendors/skydio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skydio-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skydio.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.skydio.com/press/media-resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Skydio
- group: commercial
  href: https://artifacts.apis.io/skydio/plans/skydio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skydio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/skydio/rate-limits/skydio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skydio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skydio/finops/skydio-finops.yml
  title: ''
  type: FinOps
  url: finops/skydio-finops.yml
- group: agent
  href: https://artifacts.apis.io/skydio/agentic-access/skydio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skydio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/skydio/security/skydio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skydio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/skydio/authentication/skydio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skydio-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.skydio.com/
- group: start
  title: ''
  type: Portal
  url: https://apidocs.skydio.com/
- group: build
  title: ''
  type: DeveloperTools
  url: https://www.skydio.com/developer-tools
- group: build
  title: ''
  type: IntegrationsCatalog
  url: https://www.skydio.com/integrations-catalog
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.skydio.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.skydio.com/reference/introduction
- group: operate
  title: ''
  type: ChangeLog
  url: https://apidocs.skydio.com/changelog
- group: operate
  title: ''
  type: Support
  url: https://support.skydio.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.skydio.com/platform/reliability-dashboard
- group: learn
  title: ''
  type: Training
  url: https://www.skydio.com/skydio-academy
- group: company
  title: ''
  type: Blog
  url: https://www.skydio.com/blog
- group: start
  title: ''
  type: Login
  url: https://cloud.skydio.com/
- group: company
  title: ''
  type: Careers
  url: https://www.skydio.com/careers
created: '2026-05-23'
description: Skydio is a U.S. manufacturer of autonomous drones for public safety, defense, and enterprise customers, building self-flying aircraft such as the X10, X10D, X2, and S2+ along with the Skydio Cloud platform for fleet management, mission planning, live telemetry, and media sync. Skydio exposes a public REST API through Skydio Cloud (apidocs.skydio.com) for managing vehicles, docks, flights, missions, media, alerts, webhooks, and users, alongside on-vehicle integration interfaces such as the Control & Telemetry ICD, Android Intent API, and Attachment ICD for partners and developers.
finops:
- has_sources: false
  method: generated
  name: Skydio Finops
  primary_unit: ''
  service_category: API
  slug: skydio-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skydio.png
layout: provider
modified: '2026-05-23'
name: Skydio
nav: Providers
network: true
overview: 'Skydio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Flights API, Markers API, Vehicles API, and 4 more. Tagged areas include Autonomous Systems, Defense, Drones, Enterprise, and Fleet Management.


  The Skydio catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Skydio''s developer surface includes authentication, developer portal, documentation, API reference, changelog, support, training material, and 26 more developer resources.'
plans:
- name: Skydio Plans Pricing
  plan_count: 1
  slug: skydio-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Skydio Rate Limits
  slug: skydio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Skydio API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: skydio-rules
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 47.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.41
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.8
    catalog_earned_first_party: 0.0
    catalog_gap: 73.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 58.2
    developer_ergonomics: 55.8
    discoverability: 76.8
    operational_transparency: 54.8
  previous_composite: 50.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/skydio/skydio-2026-06-20T194013.png
security:
- kind: authentication
  name: Skydio Authentication
  slug: skydio-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Skydio Domain Security
  slug: skydio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skydio
tags:
- Autonomous Systems
- Defense
- Drones
- Enterprise
- Fleet Management
- Public Safety
- Robotics
- UAV
website: https://www.skydio.com/
---
