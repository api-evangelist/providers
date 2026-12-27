---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 33.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://spectrumoutage.us/api/v1
  baseurl_source: declared
  description: City, state, and ZIP lookup
  name: SpectrumOutage API Locations API
  phrasing_intents:
  - id: getCity
    intent: Get outage data for a city
    question: How many Spectrum outages are reported in Los Angeles right now?
  - id: listStates
    intent: List state outage report counts
    question: Which US states have the most Spectrum outage reports this month?
  - id: getState
    intent: Get outage data for a state
    question: How much of a state is down right now?
  - id: getZipStatus
    intent: Check outage status for a ZIP code
    question: Is there a Spectrum outage in my ZIP code?
  phrasing_ops: 4
  slug: spectrumoutage-api-locations-api
- baseURL: https://spectrumoutage.us/api/v1
  baseurl_source: declared
  description: Map pin and cluster data
  name: SpectrumOutage API Map API
  phrasing_intents:
  - id: getMapData
    intent: Get outage map pins and clusters
    question: How do I show Spectrum outages on a map?
  phrasing_ops: 1
  slug: spectrumoutage-api-map-api
- baseURL: https://spectrumoutage.us/api/v1
  baseurl_source: declared
  description: Outage report listing and submission
  name: SpectrumOutage API Reports API
  phrasing_intents:
  - id: listReports
    intent: List community outage reports
    question: What internet outages are being reported in my ZIP code?
  - id: createReport
    intent: Report an outage
    question: How do I report an internet outage to the community?
  phrasing_ops: 2
  slug: spectrumoutage-api-reports-api
- baseURL: https://spectrumoutage.us/api/v1
  baseurl_source: declared
  description: Dashboard and aggregate statistics
  name: SpectrumOutage API Stats API
  phrasing_intents:
  - id: getStats
    intent: Get Spectrum outage dashboard stats
    question: How many Spectrum outages were reported in the last 30 minutes?
  phrasing_ops: 1
  slug: spectrumoutage-api-stats-api
artifact_total: 14
collections:
- collection_type: open
  name: SpectrumOutage API
  slug: open-spectrumoutage-api
common:
- group: company
  title: ''
  type: Blog
  url: https://spectrumoutage.us/blog
- group: company
  title: ''
  type: Website
  url: https://www.spectrumoutage.us/
- group: agent
  href: https://artifacts.apis.io/spectrumoutage-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/spectrumoutage-api/overlays/spectrumoutage-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spectrumoutage-api-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/spectrumoutage-api/security/spectrumoutage-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spectrumoutage-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spectrumoutage-api/authentication/spectrumoutage-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spectrumoutage-api-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.spectrumoutage.us
- group: docs
  title: ''
  type: Documentation
  url: https://api.spectrumoutage.us
- group: docs
  title: ''
  type: APIReference
  url: https://api.spectrumoutage.us
- group: start
  title: ''
  type: GettingStarted
  url: https://api.spectrumoutage.us/#introduction
- group: operate
  title: ''
  type: Support
  url: https://spectrumoutage.us/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usspectrumoutage-us
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/usspectrumoutage-us/spectrum-outage-api
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/56702125/2sBY4PMzPS
- group: commercial
  title: ''
  type: Pricing
  url: https://rapidapi.com/usspectrumoutageus/api/spectrumoutage
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spectrumoutage.us/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spectrumoutage.us/privacy-policy
- group: commercial
  title: ''
  type: License
  url: https://spectrumoutage.us/disclaimer
- group: operate
  title: ''
  type: ChangeLog
  url: https://spectrumoutage.us/support-us
- group: operate
  href: https://artifacts.apis.io/spectrumoutage-api/changelog/spectrumoutage-api-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spectrumoutage-api-changelog.yml
- group: design
  href: https://artifacts.apis.io/spectrumoutage-api/conventions/spectrumoutage-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spectrumoutage-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/spectrumoutage-api/errors/spectrumoutage-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spectrumoutage-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spectrumoutage-api/lifecycle/spectrumoutage-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spectrumoutage-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spectrumoutage-api/conformance/spectrumoutage-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spectrumoutage-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/spectrumoutage-api/data-model/spectrumoutage-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spectrumoutage-api-data-model.yml
- group: operate
  href: https://artifacts.apis.io/spectrumoutage-api/rate-limits/spectrumoutage-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spectrumoutage-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spectrumoutage-api/plans/spectrumoutage-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spectrumoutage-api-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/spectrumoutage-api/packages/spectrumoutage-api-packages.yml
  title: ''
  type: Packages
  url: packages/spectrumoutage-api-packages.yml
- group: commercial
  href: https://artifacts.apis.io/spectrumoutage-api/terms/spectrumoutage-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spectrumoutage-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spectrumoutage-api/privacy/spectrumoutage-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spectrumoutage-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spectrumoutage-api/eligibility/spectrumoutage-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spectrumoutage-api-eligibility.yml
created: '2026-07-17'
description: 'Community-powered REST API for live Spectrum internet, TV, and phone outage data across the United States, published by SpectrumOutage.us — an independent outage tracker with no affiliation to Charter Communications or Spectrum. The v1 API exposes eight operations over crowdsourced outage reports: national dashboard statistics with an hourly timeline and service breakdown, a paginated report feed, outage submission, city and state lookups by slug, ZIP-code status (issues_reported / all_clear) with the reports behind it, and map pin/cluster data over a 1h, 24h or 48h window. Access is a bearer API key issued manually by email, or through a free RapidAPI plan; the provider also publishes an OpenAPI 3.0.3 specification, an agent-facing llm.txt on both hosts, a Postman collection, and an open outage dataset mirrored to GitHub, Hugging Face, Kaggle and Figshare.'
finops:
- has_sources: true
  method: derived
  name: SpectrumOutage API Finops
  primary_unit: subscription
  service_category: ''
  slug: spectrumoutage-api-finops
  template: false
image: https://spectrumoutage.us/icons/icon-192.png
layout: provider
modified: '2026-10-06'
name: SpectrumOutage API
nav: Providers
network: true
overview: 'SpectrumOutage API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Locations API, Map API, Reports API, and 1 more. Tagged areas include Spectrum, Outage, Internet, TV, and Phone.


  The SpectrumOutage API catalog on APIs.io includes 1 Spectral governance ruleset.


  SpectrumOutage API''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, support, pricing, and 24 more developer resources.'
plans:
- name: SpectrumOutage API Plans Pricing
  plan_count: 1
  slug: spectrumoutage-api-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: SpectrumOutage API Rate Limits
  slug: spectrumoutage-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: SpectrumOutage API API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: spectrumoutage-api-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.79
  coverage:
    artifact_dirs: 33
    catalog_earned: 60.5
    catalog_earned_first_party: 16.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 65.4
    developer_ergonomics: 56.4
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 52.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spectrumoutage-api/spectrumoutage-api-2026-08-17T082021.png
security:
- kind: authentication
  name: SpectrumOutage API Authentication
  slug: spectrumoutage-api-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SpectrumOutage API Domain Security
  slug: spectrumoutage-api-domain-security
  summary_line: TLSv1.2 · DMARC
skill_count: 3
skills:
- name: Check Spectrum outage status for a location
  slug: spectrumoutage-api-check-outage-status
  url: https://artifacts.apis.io/spectrumoutage-api/skills/spectrumoutage-api-check-outage-status.md
- name: Map and trend Spectrum outage activity
  slug: spectrumoutage-api-map-outage-activity
  url: https://artifacts.apis.io/spectrumoutage-api/skills/spectrumoutage-api-map-outage-activity.md
- name: Submit a Spectrum outage report
  slug: spectrumoutage-api-submit-outage-report
  url: https://artifacts.apis.io/spectrumoutage-api/skills/spectrumoutage-api-submit-outage-report.md
slug: spectrumoutage-api
tags:
- Spectrum
- Outage
- Internet
- TV
- Phone
- Monitoring
- Status
- ZIP Code
- Telecommunications
- ISP
- Network Status
- Crowdsourced
website: https://www.spectrumoutage.us/
---
