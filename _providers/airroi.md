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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: AirROI Agentic Access
  operation_count: 29
  slug: airroi-agentic-access
  summary_line: 29 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.airroi.com
  baseurl_source: declared
  description: Calculate accurate Airbnb revenue projections using our rental property valuation and investment analysis tools. Generate property revenue estimates and performance projections based on real market da
  name: AirROI Calculator API
  slug: airroi-calculator-api
- baseURL: https://api.airroi.com
  baseurl_source: declared
  description: Access comprehensive Airbnb listings and vacation rental search capabilities through our property data API. Search and analyze short-term rental listing data across multiple markets to find investment
  name: AirROI Listings API
  slug: airroi-listings-api
- baseURL: https://api.airroi.com
  baseurl_source: declared
  description: Analyze STR market analysis data including rental market data, occupancy rates, and ADR trends. Get insights into short-term rental market trends, historical performance metrics, and future market out
  name: AirROI Markets API
  slug: airroi-markets-api
- baseURL: https://api.airroi.com
  baseurl_source: declared
  description: Estimate a property's **base price**, then calculate **calendar prices** with optional rules and limits. You can also supply your own base price. Both endpoints return itemized explanations; neither s
  name: AirROI Price Recommendation API
  slug: airroi-price-recommendation-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/airroi/capabilities/airroi-capability-edges.yml
  title: AirROI Business Capability Map
  type: CapabilityMap
  url: capabilities/airroi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/airroi/agentic-access/airroi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/airroi-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/airroi/plans/airroi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airroi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/airroi/rules/airroi-rules.yml
  title: ''
  type: Spectral
  url: rules/airroi-rules.yml
- group: design
  href: https://artifacts.apis.io/airroi/json-ld/airroi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/airroi-context.jsonld
- group: design
  href: https://artifacts.apis.io/airroi/vocabulary/airroi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/airroi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/airroi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/airroi/data-model/airroi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airroi-data-model.yml
- group: design
  href: https://artifacts.apis.io/airroi/errors/airroi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airroi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/airroi/conformance/airroi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airroi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/airroi/llms/airroi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airroi-llms.txt
- group: other
  href: https://artifacts.apis.io/airroi/hosts/airroi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airroi-hosts.yml
- group: other
  href: https://artifacts.apis.io/airroi/vendors/airroi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/airroi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/airroi/authentication/airroi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airroi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/airroi/security/airroi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airroi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.airroi.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.airroi.com/api/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://www.airroi.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.airroi.com/api/developer
- group: operate
  title: ''
  type: Support
  url: https://www.airroi.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.airroi.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.airroi.com/api/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airroi.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airroi.com/policy
created: '2026-11-29'
description: AirROI provides a comprehensive Airbnb data API delivering short‑term rental analytics, market insights, and dynamic pricing tools. The platform aggregates over 20 million listings across 190+ countries, offering developers access to occupancy rates, ADR, revenue estimates, and granular listing‑level data. AirROI’s services include a free calculator, market atlas visualizations, and enterprise‑grade API endpoints for real‑time data integration, helping property owners and analysts maximize ROI.
image: https://www.airroi.com/static/airroi-1200x900-landscape.png
json_schemas:
- name: Revenue Estimate Response
  property_count: 8
  slug: airroi-calculator-estimate-response
- name: Calendar Price request
  property_count: 11
  slug: airroi-calendar-price-recommendation-request
- name: CombinedMetricsResponse
  property_count: 2
  slug: airroi-combined-metrics-response
- name: FuturePacingResponse
  property_count: 2
  slug: airroi-future-pacing-response
- name: RankingRequest
  property_count: 8
  slug: airroi-ranking-request
- name: ScanResponse
  property_count: 3
  slug: airroi-scan-response
jsonld:
- class_count: 120
  name: Airroi Context
  property_count: 215
  slug: airroi-context
layout: provider
modified: '2026-11-29'
name: AirROI
nav: Providers
network: true
overview: 'AirROI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Calculator API, Listings API, Markets API, and 1 more. Tagged areas include Company, Data, Analytics, and Real Estate.


  The AirROI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AirROI''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: AirROI Plans Pricing
  plan_count: 1
  slug: airroi-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: AirROI API Rules
  rule_count: 68
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 9
  slug: airroi-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.61
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 48.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/airroi/airroi-2026-12-08T092410.png
security:
- kind: authentication
  name: AirROI Authentication
  slug: airroi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AirROI Domain Security
  slug: airroi-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: listings
  slug: airroi-listings
  url: https://artifacts.apis.io/airroi/skills/airroi-listings.md
slug: airroi
tags:
- Company
- Data
- Analytics
- Real Estate
website: https://www.airroi.com
---
