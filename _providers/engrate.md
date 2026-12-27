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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Engrate Agentic Access
  operation_count: 76
  slug: engrate-agentic-access
  summary_line: 76 operations · 17 acting
api_count: 2
apis:
- baseURL: https://api.engrate.io
  baseurl_source: declared
  description: The audit-logs API from Engrate — 1 operation(s) for audit-logs.
  name: Engrate Audit Logs API
  slug: engrate-audit-logs-api
- baseURL: https://api.engrate.io
  baseurl_source: declared
  description: Abonnement von Änderungsereignissen.
  name: Engrate Benachrichtigung API
  slug: engrate-benachrichtigung-api
- baseURL: https://api.engrate.io
  baseurl_source: declared
  description: Umsetzungsstand und Betriebsinformationen.
  name: Engrate Betrieb API
  slug: engrate-betrieb-api
- baseURL: https://api.engrate.io
  baseurl_source: declared
  description: Abweichende Sichtweisen als Vorgang mit definiertem Endzustand.
  name: Engrate Clearing API
  slug: engrate-clearing-api
- baseURL: https://api.engrate.io
  baseurl_source: declared
  description: The Core API from Engrate — 5 operation(s) for core.
  name: Engrate Core API
  slug: engrate-core-api
- baseURL: https://api.engrate.io
  baseurl_source: declared
  description: The Cost Of Energy API from Engrate — 5 operation(s) for cost of energy.
  name: Engrate Cost Of Energy API
  slug: engrate-cost-of-energy-api
- baseURL: https://api.engrate.io
  baseurl_source: declared
  description: The geo API from Engrate — 1 operation(s) for geo.
  name: Engrate Geo API
  slug: engrate-geo-api
- baseURL: https://api.engrate.io
  baseurl_source: declared
  description: The holidays API from Engrate — 1 operation(s) for holidays.
  name: Engrate Holidays API
  slug: engrate-holidays-api
- baseURL: https://api.engrate.io
  baseurl_source: declared
  description: Einzelressourcen der referenzierten Netz-, Markt- und Messlokationen.
  name: Engrate Lokationen API
  slug: engrate-lokationen-api
- baseURL: https://api.engrate.io
  baseurl_source: declared
  description: Abruf und Pflege von Lokationsbündeln in der Hoheit des Netzbetreibers.
  name: Engrate Lokationsbündel API
  slug: engrate-lokationsb-ndel-api
- baseURL: https://api.engrate.io
  baseurl_source: declared
  description: The mabis API from Engrate — 13 operation(s) for mabis.
  name: Engrate Mabis API
  slug: engrate-mabis-api
- baseURL: https://api.engrate.io
  baseurl_source: declared
  description: Übergabepaket beim Wechsel des zuständigen Netzbetreibers.
  name: Engrate Netzbetreiberwechsel API
  slug: engrate-netzbetreiberwechsel-api
- baseURL: https://api.engrate.io
  baseurl_source: declared
  description: The nl-settlement API from Engrate — 4 operation(s) for nl-settlement.
  name: Engrate Nl Settlement API
  slug: engrate-nl-settlement-api
- baseURL: https://api.engrate.io
  baseurl_source: declared
  description: The profiles API from Engrate — 2 operation(s) for profiles.
  name: Engrate Profiles API
  slug: engrate-profiles-api
- baseURL: https://api.engrate.io
  baseurl_source: declared
  description: The reference API from Engrate — 2 operation(s) for reference.
  name: Engrate Reference API
  slug: engrate-reference-api
- baseURL: https://api.engrate.io
  baseurl_source: declared
  description: The schedules API from Engrate — 10 operation(s) for schedules.
  name: Engrate Schedules API
  slug: engrate-schedules-api
- baseURL: https://api.engrate.io
  baseurl_source: declared
  description: The status-request API from Engrate — 1 operation(s) for status-request.
  name: Engrate Status Request API
  slug: engrate-status-request-api
- baseURL: https://api.engrate.io
  baseurl_source: declared
  description: The Time Series API from Engrate — 3 operation(s) for time series.
  name: Engrate Time Series API
  slug: engrate-time-series-api
artifact_total: 72
asyncapis:
- description: ''
  name: Engrate Webhooks
  slug: engrate-webhooks
common:
- group: design
  href: https://artifacts.apis.io/engrate/asyncapi/engrate-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/engrate-webhooks.yml
- group: design
  href: https://artifacts.apis.io/engrate/conventions/engrate-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/engrate-conventions.yml
- group: design
  href: https://artifacts.apis.io/engrate/conventions/engrate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/engrate-conventions.yml
- group: auth
  href: https://artifacts.apis.io/engrate/scopes/engrate-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/engrate-scopes.yml
- group: agent
  href: https://artifacts.apis.io/engrate/agentic-access/engrate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/engrate-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/engrate/rules/engrate-rules.yml
  title: ''
  type: Spectral
  url: rules/engrate-rules.yml
- group: design
  href: https://artifacts.apis.io/engrate/json-ld/engrate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/engrate-context.jsonld
- group: design
  href: https://artifacts.apis.io/engrate/vocabulary/engrate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/engrate-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/engrate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/engrate/data-model/engrate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/engrate-data-model.yml
- group: operate
  href: https://artifacts.apis.io/engrate/changelog/engrate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/engrate-changelog.yml
- group: auth
  href: https://artifacts.apis.io/engrate/authentication/engrate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/engrate-authentication.yml
- group: design
  href: https://artifacts.apis.io/engrate/errors/engrate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/engrate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/engrate/conformance/engrate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/engrate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/engrate/llms/engrate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/engrate-llms.txt
- group: other
  href: https://artifacts.apis.io/engrate/a2a/engrate-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/engrate-a2a.yml
- group: agent
  href: https://artifacts.apis.io/engrate/well-known/engrate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/engrate-well-known.yml
- group: other
  href: https://artifacts.apis.io/engrate/hosts/engrate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/engrate-hosts.yml
- group: other
  href: https://artifacts.apis.io/engrate/vendors/engrate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/engrate-vendors.yml
- group: build
  href: https://artifacts.apis.io/engrate/packages/engrate-packages.yml
  title: ''
  type: SDKs
  url: packages/engrate-packages.yml
- group: build
  href: https://artifacts.apis.io/engrate/packages/engrate-packages.yml
  title: ''
  type: Packages
  url: packages/engrate-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.engrate.io/changelog/product-updates
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/engrate
- group: auth
  href: https://artifacts.apis.io/engrate/security/engrate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/engrate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://engrate.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.engrate.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.engrate.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.engrate.io/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.engrate.io/guides/welcome
- group: commercial
  title: ''
  type: TermsOfService
  url: https://engrate.io/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://engrate.io/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/engrate/terms/engrate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/engrate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/engrate/privacy/engrate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/engrate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/engrate/eligibility/engrate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/engrate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/engrate/ai-preferences/engrate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/engrate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/engrate/data-license/engrate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/engrate-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.engrate.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.engrate.io/.well-known/skills/index.json
created: '2026-10-15'
description: Engrate provides a unified platform for energy market communication, enabling balance responsible parties and suppliers to integrate with multiple energy markets through a single API. The solution abstracts diverse market protocols, message formats, identifiers, and deadlines, allowing seamless asset trading across bidding zones. By offering a comprehensive market communication layer, Engrate reduces integration complexity, accelerates time‑to‑market, and supports cost‑of‑energy analysis, documentation, and developer tools. Book a demo or explore the docs to learn how Engrate simplifies energy market interactions.
image: https://engrate.io/og/home.png
json_schemas:
- name: AggregateAllocationPage
  property_count: 4
  slug: engrate-aggregate-allocation-page
- name: AggregateAllocationsResponse
  property_count: 1
  slug: engrate-aggregate-allocations-response
- name: AllocationsResponse
  property_count: 1
  slug: engrate-allocations-response
- name: AuditLogResponse
  property_count: 11
  slug: engrate-audit-log-response
- name: ClearingCaseWrite
  property_count: 4
  slug: engrate-clearing-case-write
- name: ClearingPeriodResponse
  property_count: 12
  slug: engrate-clearing-period-response
- name: ExchangePriorityBalanceGroupResponse
  property_count: 3
  slug: engrate-exchange-priority-balance-group-response
- name: ExchangePriorityCheckResponse
  property_count: 3
  slug: engrate-exchange-priority-check-response
- name: GeoJsonFeatureCollection
  property_count: 2
  slug: engrate-geo-json-feature-collection
- name: GetBiddingZonesResponse
  property_count: 1
  slug: engrate-get-bidding-zones-response
- name: GetControlAreasResponse
  property_count: 1
  slug: engrate-get-control-areas-response
- name: GetMeteringGridAreasResponse
  property_count: 1
  slug: engrate-get-metering-grid-areas-response
- name: GetPartiesResponse
  property_count: 1
  slug: engrate-get-parties-response
- name: GetSchedulingAreasResponse
  property_count: 1
  slug: engrate-get-scheduling-areas-response
- name: HolidaysResponse
  property_count: 1
  slug: engrate-holidays-response
- name: ImplementationStatus
  property_count: 3
  slug: engrate-implementation-status
- name: LocationBundleDocument
  property_count: 2
  slug: engrate-location-bundle-document
- name: LocationBundleList
  property_count: 2
  slug: engrate-location-bundle-list
- name: LocationBundleWrite
  property_count: 1
  slug: engrate-location-bundle-write
- name: MarketLocationDocument
  property_count: 2
  slug: engrate-market-location-document
- name: MeteringLocationDocument
  property_count: 2
  slug: engrate-metering-location-document
- name: NetworkLocationDocument
  property_count: 2
  slug: engrate-network-location-document
- name: NetworkOperatorChangePackageDocument
  property_count: 2
  slug: engrate-network-operator-change-package-document
- name: NetworkOperatorChangeRequest
  property_count: 3
  slug: engrate-network-operator-change-request
- name: NLImbalanceReportDetailResponse
  property_count: 2
  slug: engrate-nlimbalance-report-detail-response
- name: NLImbalanceReportListResponse
  property_count: 1
  slug: engrate-nlimbalance-report-list-response
- name: NLImbalanceSummaryResponse
  property_count: 5
  slug: engrate-nlimbalance-summary-response
- name: NLImbalanceTimeSeriesListResponse
  property_count: 1
  slug: engrate-nlimbalance-time-series-list-response
- name: ObjectionResponse
  property_count: 11
  slug: engrate-objection-response
- name: PendingResult
  property_count: 2
  slug: engrate-pending-result
- name: ProfileListResponse
  property_count: 1
  slug: engrate-profile-list-response
- name: ProfileRequestBody
  property_count: 8
  slug: engrate-profile-request-body
- name: ProfileResponse
  property_count: 11
  slug: engrate-profile-response
- name: ScheduleSeriesResponse
  property_count: 9
  slug: engrate-schedule-series-response
- name: ScheduleVersionResponse
  property_count: 14
  slug: engrate-schedule-version-response
- name: SimplifiedTariffResponse
  property_count: 3
  slug: engrate-simplified-tariff-response
- name: StatusRequestCreate
  property_count: 3
  slug: engrate-status-request-create
- name: StatusRequestResponse
  property_count: 5
  slug: engrate-status-request-response
- name: SubscriptionWrite
  property_count: 3
  slug: engrate-subscription-write
- name: Tariff
  property_count: 8
  slug: engrate-tariff
- name: TimeSliceDocument
  property_count: 2
  slug: engrate-time-slice-document
- name: TimeSliceList
  property_count: 2
  slug: engrate-time-slice-list
- name: TimeSliceWrite
  property_count: 4
  slug: engrate-time-slice-write
jsonld:
- class_count: 120
  name: Engrate Context
  property_count: 224
  slug: engrate-context
layout: provider
modified: '2026-10-15'
name: Engrate
nav: Providers
network: true
overview: 'Engrate publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Audit Logs API, Benachrichtigung API, Betrieb API, and 15 more. Tagged areas include Company, Energy, Platform, Integration, and Markets.


  The Engrate catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Engrate''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, and 33 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Engrate API Rules
  rule_count: 62
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 15
  slug: engrate-rules
scopes:
- name: Engrate Scopes
  scope_count: 5
  slug: engrate-scopes
  summary_line: 5 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 13.2
      score: 22.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.94
  coverage:
    artifact_dirs: 38
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 75.8
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/engrate/engrate-2026-11-03T131528.png
security:
- kind: authentication
  name: Engrate Authentication
  slug: engrate-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Engrate Domain Security
  slug: engrate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: engrate-calculate-tariff-cost
  slug: engrate-calculate-tariff-cost
  url: https://artifacts.apis.io/engrate/skills/engrate-calculate-tariff-cost.md
- name: engrate-create-and-validate-clearing-period
  slug: engrate-create-and-validate-clearing-period
  url: https://artifacts.apis.io/engrate/skills/engrate-create-and-validate-clearing-period.md
- name: engrate-engr-ate-create-schedule-workflow
  slug: engrate-engr-ate-create-schedule-workflow
  url: https://artifacts.apis.io/engrate/skills/engrate-engr-ate-create-schedule-workflow.md
- name: engrate-engrave-create-and-retrieve-profile
  slug: engrate-engrave-create-and-retrieve-profile
  url: https://artifacts.apis.io/engrate/skills/engrate-engrave-create-and-retrieve-profile.md
slug: engrate
tags:
- Company
- Energy
- Platform
- Integration
- Markets
website: https://engrate.io/
---
