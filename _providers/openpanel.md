---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 15.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: OpenPanel Agentic Access
  operation_count: 80
  slug: openpanel-agentic-access
  summary_line: 80 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.openpanel.dev
  baseurl_source: declared
  description: Legacy event ingestion (deprecated, use /track)
  name: OpenPanel Event API
  slug: openpanel-event-api
- baseURL: https://api.openpanel.dev
  baseurl_source: declared
  description: Export data
  name: OpenPanel Export API
  slug: openpanel-export-api
- baseURL: https://api.openpanel.dev
  baseurl_source: declared
  description: Import historical data
  name: OpenPanel Import API
  slug: openpanel-import-api
- baseURL: https://api.openpanel.dev
  baseurl_source: declared
  description: Query analytics data
  name: OpenPanel Insights API
  slug: openpanel-insights-api
- baseURL: https://api.openpanel.dev
  baseurl_source: declared
  description: Manage projects and clients
  name: OpenPanel Manage API
  slug: openpanel-manage-api
- baseURL: https://api.openpanel.dev
  baseurl_source: declared
  description: Identify and update user profiles
  name: OpenPanel Profile API
  slug: openpanel-profile-api
- baseURL: https://api.openpanel.dev
  baseurl_source: declared
  description: Track events and sessions
  name: OpenPanel Track API
  slug: openpanel-track-api
artifact_total: 22
collections:
- collection_type: open
  name: OpenPanel Event API
  slug: open-openpanel-event-api
- collection_type: open
  name: OpenPanel Event Export API
  slug: open-openpanel-export-api
- collection_type: open
  name: OpenPanel Event Import API
  slug: open-openpanel-import-api
- collection_type: open
  name: OpenPanel Event Insights API
  slug: open-openpanel-insights-api
- collection_type: open
  name: OpenPanel Event Manage API
  slug: open-openpanel-manage-api
- collection_type: open
  name: OpenPanel Event Profile API
  slug: open-openpanel-profile-api
- collection_type: open
  name: OpenPanel Event Track API
  slug: open-openpanel-track-api
- collection_type: open
  name: OpenPanel API
  slug: open-openpanel
common:
- group: commercial
  href: https://artifacts.apis.io/openpanel/plans/openpanel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openpanel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openpanel/rate-limits/openpanel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openpanel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openpanel/finops/openpanel-finops.yml
  title: ''
  type: FinOps
  url: finops/openpanel-finops.yml
- group: other
  href: https://artifacts.apis.io/openpanel/capabilities/openpanel-capability-edges.yml
  title: OpenPanel Business Capability Map
  type: CapabilityMap
  url: capabilities/openpanel-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openpanel/agentic-access/openpanel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openpanel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openpanel/security/openpanel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openpanel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openpanel/security/openpanel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openpanel-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openpanel
- group: company
  title: ''
  type: Website
  url: https://openpanel.dev
- group: docs
  title: ''
  type: Documentation
  url: https://openpanel.dev/docs
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Openpanel-dev/openpanel
- group: start
  title: ''
  type: GettingStarted
  url: https://openpanel.dev/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://openpanel.dev/blog
- group: other
  title: ''
  type: SelfHosting
  url: https://openpanel.dev/docs/self-hosting
- group: start
  title: ''
  type: Login
  url: https://dashboard.openpanel.dev
- group: agent
  title: ''
  type: LlmsText
  url: https://openpanel.dev/llms.txt
created: '2026-03-26'
description: OpenPanel is an open source product analytics platform that provides event tracking, user journey analysis, real-time dashboards, and funnel analysis, offering a privacy-friendly alternative to tools like Mixpanel and Amplitude.
finops:
- has_sources: false
  method: generated
  name: OpenPanel Finops
  primary_unit: request
  service_category: API
  slug: openpanel-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openpanel.png
layout: provider
modified: '2026-05-19'
name: OpenPanel
nav: Providers
network: true
overview: 'OpenPanel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Event API, Export API, Import API, and 4 more. Tagged areas include Event Tracking, Funnels, Open Source, Product Analytics, and Real-Time Analytics.


  The OpenPanel catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenPanel''s developer surface includes documentation, GitHub presence, getting-started guide, engineering blog, and 12 more developer resources.'
plans:
- name: OpenPanel Plans Pricing
  plan_count: 3
  slug: openpanel-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: OpenPanel Rate Limits
  slug: openpanel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: OpenPanel API Rules
  rule_count: 41
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 7
  slug: openpanel-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.02
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 46.4
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 29.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openpanel/openpanel-2026-06-20T191030.png
security:
- kind: domain-security
  name: OpenPanel Domain Security
  slug: openpanel-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: OpenPanel Vulnerability Disclosure
  slug: openpanel-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: openpanel
tags:
- Event Tracking
- Funnels
- Open Source
- Product Analytics
- Real-Time Analytics
- User Analytics
website: https://openpanel.dev
---
