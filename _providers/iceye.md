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
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: ICEYE Agentic Access
  operation_count: 14
  slug: iceye-agentic-access
  summary_line: 14 operations · 3 acting
api_count: 1
apis:
- description: Search, list, purchase, and retrieve products from ICEYE's archive of 60,000+ SAR scenes. Endpoints cover catalog item search, listing, purchase, and retrieval of purchased items for download.
  name: ICEYE Catalog API
  slug: catalog
- description: Direct tasking interface to the ICEYE SAR constellation. Create tasks up to 14 days in advance with no feasibility study, retrieve task status, list tasks, cancel tasks, fetch task scenes, and price t
  name: ICEYE Tasking API
  slug: tasking
- description: Account and company context API providing identity, entitlement, and organizational metadata that frames Catalog and Tasking calls.
  name: ICEYE Company API
  slug: company
- description: Web platform at platform.iceye.com for browsing catalog imagery, submitting tasking orders, monitoring task status, and downloading delivered SAR products through the same backend as the API Platform.
  name: ICEYE Platform
  slug: platform
- baseURL: https://api.iceye.com
  baseurl_source: declared
  description: The Catalog API from ICEYE — 5 operation(s) for catalog.
  name: ICEYE Catalog API
  slug: iceye-catalog-api
- baseURL: https://api.iceye.com
  baseurl_source: declared
  description: The Company API from ICEYE — 3 operation(s) for company.
  name: ICEYE Company API
  slug: iceye-company-api
- baseURL: https://api.iceye.com
  baseurl_source: declared
  description: The Tasking API from ICEYE — 5 operation(s) for tasking.
  name: ICEYE Tasking API
  slug: iceye-tasking-api
artifact_total: 19
collections:
- collection_type: open
  name: ICEYE Constellation Catalog API
  slug: open-iceye-catalog-api
- collection_type: open
  name: ICEYE Constellation Catalog Company API
  slug: open-iceye-company-api
- collection_type: open
  name: ICEYE Constellation Catalog Tasking API
  slug: open-iceye-tasking-api
- collection_type: open
  name: ICEYE Constellation API
  slug: open-iceye
common:
- group: other
  href: https://artifacts.apis.io/iceye/capabilities/iceye-capability-edges.yml
  title: ICEYE Business Capability Map
  type: CapabilityMap
  url: capabilities/iceye-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/iceye/plans/iceye-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iceye-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/iceye/rate-limits/iceye-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/iceye-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/iceye/finops/iceye-finops.yml
  title: ''
  type: FinOps
  url: finops/iceye-finops.yml
- group: agent
  href: https://artifacts.apis.io/iceye/agentic-access/iceye-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/iceye-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/iceye/security/iceye-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/iceye-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/iceye/security/iceye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iceye-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/iceye/authentication/iceye-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iceye-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.iceye.com/
- group: other
  title: ''
  type: SARData
  url: https://www.iceye.com/sar-data
- group: other
  title: ''
  type: SARDataAPI
  url: https://www.iceye.com/sar-data/api
- group: other
  title: ''
  type: Tasking
  url: https://www.iceye.com/sar-data/tasking
- group: docs
  title: ''
  type: Documentation
  url: https://docs.iceye.com/
- group: docs
  title: ''
  type: APIDocumentation
  url: https://docs.iceye.com/constellation/api/1.0/
- group: other
  title: ''
  type: Platform
  url: https://platform.iceye.com/
- group: other
  title: ''
  type: ProductDocuments
  url: https://www.iceye.com/resources/product-documents
- group: other
  title: ''
  type: FloodInsights
  url: https://www.iceye.com/solutions/natural-catastrophe-insights/flood-insights
- group: other
  title: ''
  type: WildfireInsights
  url: https://www.iceye.com/solutions/natural-catastrophe-insights/wildfire-insights
- group: other
  title: ''
  type: HurricaneInsights
  url: https://www.iceye.com/solutions/natural-catastrophe-insights/hurricane-insights
- group: other
  title: ''
  type: MissionSystems
  url: https://www.iceye.com/government-and-defense/mission-systems
- group: company
  title: ''
  type: Newsroom
  url: https://www.iceye.com/newsroom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/iceye-ltd/
- group: other
  title: ''
  type: X
  url: https://x.com/ICEYEfi
- group: company
  title: ''
  type: Blog
  url: https://www.iceye.com/blog/rss.xml
created: '2026-05-23'
description: ICEYE operates the world's largest constellation of small Synthetic Aperture Radar (SAR) satellites, delivering all-weather day-and-night imagery down to 25 cm resolution across multiple modes. The ICEYE API Platform at api.iceye.com exposes a Catalog API over an archive of 60,000+ SAR scenes and a Tasking API that lets customers schedule the constellation up to 14 days in advance without a feasibility study or human-in-the-loop. A companion Company API exposes account context. Beyond raw imagery, ICEYE publishes natural catastrophe products - Flood Insights, Wildfire Insights, and Hurricane Insights - used by insurance, government, banking, and utilities customers, and ships Gen 4 ISR, ISR Cell, Connect, and Federate sovereign mission systems for defense and intelligence.
finops:
- has_sources: false
  method: generated
  name: ICEYE Finops
  primary_unit: ''
  service_category: API
  slug: iceye-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iceye.png
layout: provider
modified: '2026-05-23'
name: ICEYE
nav: Providers
network: true
overview: 'ICEYE publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Catalog API, Company API, Tasking API, and 4 more. Tagged areas include SAR, Satellite Imagery, Earth Observation, Tasking, and Catalog.


  The ICEYE catalog on APIs.io includes 1 Spectral governance ruleset.


  ICEYE''s developer surface includes authentication, documentation, engineering blog, and 21 more developer resources.'
plans:
- name: ICEYE Plans Pricing
  plan_count: 1
  slug: iceye-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: ICEYE Rate Limits
  slug: iceye-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: ICEYE API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: iceye-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.92
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 29.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/iceye/iceye-2026-06-20T183148.png
security:
- kind: authentication
  name: ICEYE Authentication
  slug: iceye-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ICEYE Domain Security
  slug: iceye-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ICEYE Vulnerability Disclosure
  slug: iceye-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: iceye
tags:
- SAR
- Satellite Imagery
- Earth Observation
- Tasking
- Catalog
- Flood Monitoring
- Disaster Response
- Defense
- ISR
- Geospatial
- All-Weather
- Remote Sensing
website: https://www.iceye.com/
---
