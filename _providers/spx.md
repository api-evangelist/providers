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
    openapi_examples: verified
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
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: SPX Graphics Agentic Access
  operation_count: 13
  slug: spx-agentic-access
  summary_line: 13 operations · 4 acting
api_count: 1
apis:
- baseURL: http://localhost:5656
  baseurl_source: spec
  description: Save and load custom JSON data
  name: SPX Graphics Data API
  slug: spx-data-api
- baseURL: http://localhost:5656
  baseurl_source: spec
  description: Invoke functions in custom SPX extensions
  name: SPX Graphics Extensions API
  slug: spx-extensions-api
- baseURL: http://localhost:5656
  baseurl_source: spec
  description: File listing from the ASSETS folder
  name: SPX Graphics Files API
  slug: spx-files-api
- baseURL: http://localhost:5656
  baseurl_source: spec
  description: Control individual rundown items (play, stop, continue, update)
  name: SPX Graphics Item API
  slug: spx-item-api
- baseURL: http://localhost:5656
  baseurl_source: spec
  description: Control rundown focus and item playback
  name: SPX Graphics Rundown API
  slug: spx-rundown-api
artifact_total: 23
collections:
- collection_type: open
  name: SPX Graphics Control Data API
  slug: open-spx-data-api
- collection_type: open
  name: SPX Graphics Control Data Extensions API
  slug: open-spx-extensions-api
- collection_type: open
  name: SPX Graphics Control Data Files API
  slug: open-spx-files-api
- collection_type: open
  name: SPX Graphics Control API
  slug: open-spx-graphics-control-api
- collection_type: open
  name: SPX Graphics Control Data Item API
  slug: open-spx-item-api
- collection_type: open
  name: SPX Graphics Control Data Rundown API
  slug: open-spx-rundown-api
common:
- group: commercial
  href: https://artifacts.apis.io/spx/plans/spx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spx/rate-limits/spx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spx-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spx/finops/spx-finops.yml
  title: ''
  type: FinOps
  url: finops/spx-finops.yml
- group: other
  href: https://artifacts.apis.io/spx/capabilities/spx-capability-edges.yml
  title: SPX Graphics Business Capability Map
  type: CapabilityMap
  url: capabilities/spx-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spx/agentic-access/spx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spx/security/spx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spx-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spxgraphics
- group: company
  title: ''
  type: Website
  url: https://spxgraphics.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/TuomoKu/SPX-GC
- group: docs
  title: ''
  type: Documentation
  url: https://spxgc.tawk.help/
- group: other
  title: ''
  type: KnowledgeBase
  url: https://spxgc.tawk.help/
- group: company
  title: ''
  type: Blog
  url: https://spxgraphics.com/blog
created: '2026-05-02'
description: SPX Graphics is an open-source, browser-based graphics control system for live video productions and live streams. It provides a REST API for external control of graphics templates, rundowns, and playback via integrations with CasparCG, OBS, vMix, and similar broadcast software. SPX enables operators to trigger, control, and update live graphics overlays programmatically or via UI.
examples:
- key_count: 4
  name: SPX Graphics Direct Playout Example
  slug: spx-direct-playout-example
- key_count: 4
  name: SPX Graphics Load Rundown Example
  slug: spx-load-rundown-example
finops:
- has_sources: false
  method: generated
  name: SPX Graphics Finops
  primary_unit: request
  service_category: API
  slug: spx-finops
  template: true
image: https://spxgraphics.com/wp-content/uploads/2021/05/spx-logo.png
json_schemas:
- name: SPX Rundown Item
  property_count: 8
  slug: spx-rundown-item
json_structures:
- name: SPX Graphics Rundown Item Structure
  property_count: 0
  slug: spx-rundown-item-structure
jsonld:
- class_count: 20
  name: Spx Context
  property_count: 4
  slug: spx-context
layout: provider
modified: '2026-05-19'
name: SPX Graphics
nav: Providers
network: true
overview: 'SPX Graphics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Data API, Extensions API, Files API, and 2 more. Tagged areas include Broadcast, Graphics, Live Production, Media, and Streaming.


  The SPX Graphics catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SPX Graphics'' developer surface includes GitHub presence, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: SPX Graphics Plans Pricing
  plan_count: 3
  slug: spx-plans-pricing
press:
- date: ''
  title: 'S&P Global: Essential Intelligence'
  url: https://www.spglobal.com/en
- date: ''
  title: SPX Announces Purchase of ULC Robotics
  url: https://spx.com/spx-announces-purchase-of-ulc-robotics/
- date: ''
  title: Lone Star Announces Sale of SPX FLOW to ITT Inc. - Via TT
  url: https://via.tt.se/pressmeddelande/4177141/lone-star-announces-sale-of-spx-flow-to-itt-inc?publisherId=259167&lang=en
- date: ''
  title: ITT CEO Luca Savi Discusses SPX FLOW Acquisition on ...
  url: https://www.linkedin.com/posts/itt_itt-flow-nyse-activity-7437515093598281728-QW7g
- date: ''
  title: SPX FLOW and Siemens collaborate on revolutionary ...
  url: https://www.prnewswire.com/news-releases/spx-flow-and-siemens-collaborate-on-revolutionary-digital-twin-and-ai-product-design-302363262.html
random_paper: 27
rate_limits:
- limit_count: 5
  name: SPX Graphics Rate Limits
  slug: spx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SPX Graphics — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: spx-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: SPX Graphics API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 6
  slug: spx-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.28
  coverage:
    artifact_dirs: 22
    catalog_earned: 52.4
    catalog_earned_first_party: 0.0
    catalog_gap: 62.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 57.7
    developer_ergonomics: 23.3
    discoverability: 50.0
    operational_transparency: 26.2
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spx/spx-2026-06-20T194423.png
security:
- kind: domain-security
  name: SPX Graphics Domain Security
  slug: spx-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: spx
tags:
- Broadcast
- Graphics
- Live Production
- Media
- Streaming
- Video Production
- Fortune 1000
website: https://spxgraphics.com
---
