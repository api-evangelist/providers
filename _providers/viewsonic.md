---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://oapi.myviewboard.com
  baseurl_source: declared
  description: RESTful API for myViewBoard Manager that lets IT administrators integrate third-party platforms with the ViewSonic devices an entity manages - listing playlists, multimedia, groups and devices, readin
  name: myViewBoard Open API
  slug: myviewboard-open-api
artifact_total: 16
common:
- group: commercial
  href: https://artifacts.apis.io/viewsonic/plans/viewsonic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viewsonic-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/viewsonic/rules/viewsonic-rules.yml
  title: ''
  type: Spectral
  url: rules/viewsonic-rules.yml
- group: design
  href: https://artifacts.apis.io/viewsonic/json-ld/viewsonic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/viewsonic-context.jsonld
- group: design
  href: https://artifacts.apis.io/viewsonic/vocabulary/viewsonic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/viewsonic-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/viewsonic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/viewsonic/data-model/viewsonic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/viewsonic-data-model.yml
- group: design
  href: https://artifacts.apis.io/viewsonic/conventions/viewsonic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/viewsonic-conventions.yml
- group: auth
  href: https://artifacts.apis.io/viewsonic/authentication/viewsonic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/viewsonic-authentication.yml
- group: design
  href: https://artifacts.apis.io/viewsonic/lifecycle/viewsonic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/viewsonic-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/viewsonic/errors/viewsonic-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/viewsonic-error-codes.yml
- group: design
  href: https://artifacts.apis.io/viewsonic/conformance/viewsonic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viewsonic-conformance.yml
- group: other
  href: https://artifacts.apis.io/viewsonic/overlays/viewsonic-myviewboard-open-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/viewsonic-myviewboard-open-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/viewsonic/well-known/viewsonic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viewsonic-well-known.yml
- group: other
  href: https://artifacts.apis.io/viewsonic/hosts/viewsonic-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/viewsonic-hosts.yml
- group: other
  href: https://artifacts.apis.io/viewsonic/vendors/viewsonic-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/viewsonic-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: company
  title: ''
  type: Website
  url: https://www.viewsonic.com
- group: auth
  href: https://artifacts.apis.io/viewsonic/security/viewsonic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viewsonic-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.viewsonic.com/us/blog
- group: operate
  title: ''
  type: Support
  url: https://support.viewsonic.com/en/support/home
- group: start
  title: ''
  type: Login
  url: https://www.viewsonic.com/us/customer/account/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.viewsonic.com/us/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.viewsonic.com/us/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://www.viewsonic.com/us/about-us
- group: other
  title: ''
  type: Leadership
  url: https://www.viewsonic.com/us/leadership
- group: company
  title: ''
  type: Press
  url: https://www.viewsonic.com/us/pressroom
- group: other
  title: ''
  type: Listing
  url: https://forgeglobal.com/viewsonic_stock/
created: '2026-12-24'
description: ViewSonic is a California-based visual technology company, founded in 1987 by James Chu as KeyPoint Technology and renamed ViewSonic in 1993. It designs and sells monitors, projectors, interactive and commercial displays, and education and collaboration solutions such as myViewBoard and ClassSwift, serving home, office, gaming, creative, meeting-room and classroom users worldwide.
image: https://www.viewsonic.com/static/version1798127206/frontend/viewsonic/vstheme/en_US/images/viewsonic-logo.svg
json_schemas:
- name: GetDevicesResponse
  property_count: 15
  slug: viewsonic-get-devices-response
- name: GetDevicesStatisticsResponse
  property_count: 4
  slug: viewsonic-get-devices-statistics-response
- name: GetDevicesUsageResponse
  property_count: 3
  slug: viewsonic-get-devices-usage-response
- name: GetGroupsDevicesResponse
  property_count: 7
  slug: viewsonic-get-groups-devices-response
- name: GetGroupsResponse
  property_count: 3
  slug: viewsonic-get-groups-response
- name: PostDevicesBroadcastStopResponse
  property_count: 2
  slug: viewsonic-post-devices-broadcast-stop-response
jsonld:
- class_count: 15
  name: Viewsonic Context
  property_count: 27
  slug: viewsonic-context
layout: provider
modified: '2026-12-24'
name: ViewSonic
nav: Providers
network: true
overview: 'ViewSonic is listed with 1 API on the [APIs.io](https://apis.io/) network: myViewBoard Open API. Tagged areas include Company, Monitors, Projectors, Displays, and Hardware.


  The ViewSonic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ViewSonic''s developer surface includes authentication, engineering blog, support, and 24 more developer resources.'
plans:
- name: ViewSonic Plans Pricing
  plan_count: 3
  slug: viewsonic-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: ViewSonic Rate Limits
  slug: viewsonic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: ViewSonic API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: viewsonic-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 18.4
      score: 18.7
      weight: 0.15
    base: 34.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.07
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 29.7
    discoverability: 69.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ViewSonic Authentication
  slug: viewsonic-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ViewSonic Domain Security
  slug: viewsonic-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: viewsonic-broadcast-content
  slug: viewsonic-broadcast-content
  url: https://artifacts.apis.io/viewsonic/skills/viewsonic-broadcast-content.md
- name: viewsonic-device-inventory
  slug: viewsonic-device-inventory
  url: https://artifacts.apis.io/viewsonic/skills/viewsonic-device-inventory.md
- name: viewsonic-enroll-and-broadcast-device
  slug: viewsonic-enroll-and-broadcast-device
  url: https://artifacts.apis.io/viewsonic/skills/viewsonic-enroll-and-broadcast-device.md
slug: viewsonic
tags:
- Company
- Monitors
- Projectors
- Displays
- Hardware
- Education Technology
- Consumer Electronics
website: https://www.viewsonic.com
---
