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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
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
    pagination_ratio: false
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
  score: 32.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: GameAnalytics Agentic Access
  operation_count: 12
  slug: gameanalytics-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- description: PipelineIQ raw data export streams every gameplay event as JSON objects (a metadata wrapper plus an event data object) in real time, with historical backfill, into a customer's own cloud environment -
  name: GameAnalytics Data Export (PipelineIQ)
  slug: gameanalytics-data-export-api
- baseURL: https://api.gameanalytics.com/v2
  baseurl_source: declared
  description: HMAC-signed event ingestion (Collector API).
  name: GameAnalytics Collection API
  slug: gameanalytics-collection-api
- baseURL: https://api.gameanalytics.com/v2
  baseurl_source: declared
  description: Aggregated gameplay metrics and reporting.
  name: GameAnalytics Metrics API
  slug: gameanalytics-metrics-api
- baseURL: https://api.gameanalytics.com/v2
  baseurl_source: declared
  description: Programmatic administration of games, studios, users, and permissions.
  name: GameAnalytics Organization API
  slug: gameanalytics-organization-api
artifact_total: 17
collections:
- collection_type: open
  name: GameAnalytics REST APIs Collection API
  slug: open-gameanalytics-collection-api
- collection_type: open
  name: GameAnalytics REST APIs Collection Metrics API
  slug: open-gameanalytics-metrics-api
- collection_type: open
  name: GameAnalytics REST APIs Collection Organization API
  slug: open-gameanalytics-organization-api
- collection_type: open
  name: GameAnalytics REST APIs
  slug: open-gameanalytics
common:
- group: other
  href: https://artifacts.apis.io/gameanalytics/capabilities/gameanalytics-capability-edges.yml
  title: GameAnalytics Business Capability Map
  type: CapabilityMap
  url: capabilities/gameanalytics-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gameanalytics/agentic-access/gameanalytics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gameanalytics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gameanalytics/security/gameanalytics-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gameanalytics-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gameanalytics/security/gameanalytics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gameanalytics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gameanalytics/security/gameanalytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gameanalytics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gameanalytics/authentication/gameanalytics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gameanalytics-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GameAnalytics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gameanalytics
- group: company
  title: ''
  type: Website
  url: https://gameanalytics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gameanalytics.com/
- group: commercial
  href: https://artifacts.apis.io/gameanalytics/plans/gameanalytics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gameanalytics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gameanalytics/rate-limits/gameanalytics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gameanalytics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gameanalytics/finops/gameanalytics-finops.yml
  title: ''
  type: FinOps
  url: finops/gameanalytics-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.gameanalytics.com/blog/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gameanalytics/gameanalytics-skills
created: '2026-07-01'
description: GameAnalytics is a free analytics platform purpose-built for games, used to track player behavior, retention and cohorts, progression funnels, in-game economy and resource flows, and monetization and ads analytics. Data is collected through the HMAC-signed Collection (Collector) REST API or platform SDKs, queried through the Metrics API, streamed to a customer's own cloud via PipelineIQ Data Export, and administered through the Organization API.
finops:
- has_sources: true
  method: generated
  name: GameAnalytics Finops
  primary_unit: ''
  service_category: Analytics
  slug: gameanalytics-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gameanalytics.png
layout: provider
modified: '2026-07-01'
name: GameAnalytics
nav: Providers
network: true
overview: 'GameAnalytics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Collection API, Metrics API, Organization API, and 1 more. Tagged areas include Analytics, Games, Gaming, Player Behavior, and Retention.


  The GameAnalytics catalog on APIs.io includes 1 Spectral governance ruleset.


  GameAnalytics'' developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: GameAnalytics Plans Pricing
  plan_count: 3
  slug: gameanalytics-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: GameAnalytics Rate Limits
  slug: gameanalytics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: GameAnalytics API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: gameanalytics-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.11
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 54.9
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 36.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gameanalytics/gameanalytics-2026-07-25T215409.png
security:
- kind: authentication
  name: GameAnalytics Authentication
  slug: gameanalytics-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: GameAnalytics Domain Security
  slug: gameanalytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GameAnalytics Vulnerability Disclosure
  slug: gameanalytics-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: GameAnalytics Trust Center
  slug: gameanalytics-trust-center
  summary_line: SOC 2, ISO 27001
slug: gameanalytics
tags:
- Analytics
- Games
- Gaming
- Player Behavior
- Retention
- Monetization
- Ad Analytics
- Telemetry
website: https://gameanalytics.com/
---
