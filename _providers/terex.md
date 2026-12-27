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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Terex digital solutions including MyTerex fleet management, Connected Dealer Inventory (CDI), and telematics data access for real-time machine monitoring, performance dashboards, and predictive mainte
  name: Terex Telematics API
  slug: terex-telematics
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/terex/plans/terex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/terex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/terex/rate-limits/terex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/terex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/terex/finops/terex-finops.yml
  title: ''
  type: FinOps
  url: finops/terex-finops.yml
- group: auth
  href: https://artifacts.apis.io/terex/security/terex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terex-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/terex
- group: company
  title: ''
  type: Website
  url: https://www.terex.com/
- group: operate
  title: ''
  type: Support
  url: https://www.terex.com/utilities/en/support/technicalsupport
- group: other
  title: ''
  type: Digital Solutions
  url: https://www.terex.com/en/products-solutions/digital-solutions
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/terex/refs/heads/main/vocabulary/terex-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://www.terex.com/news
created: '2026-05-03'
description: Terex Corporation is a global manufacturer of aerial work platforms and materials processing equipment. Terex provides digital telematics solutions through its MyTerex platform and Connect by Terex for remote diagnostics, fleet management, and predictive maintenance of construction and industrial equipment.
finops:
- has_sources: false
  method: generated
  name: Terex Finops
  primary_unit: request
  service_category: API
  slug: terex-finops
  template: true
image: https://www.terex.com/content/dam/terex/logos/terex-logo.png
jsonld:
- class_count: 6
  name: Terex Context
  property_count: 16
  slug: terex-context
layout: provider
modified: '2026-05-03'
name: Terex
nav: Providers
network: true
overview: 'Terex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Aerial Work Platforms, Construction Equipment, Fleet Management, Manufacturing, and Materials Processing.


  The Terex catalog on APIs.io includes 1 JSON-LD context.


  Terex''s developer surface includes support, engineering blog, and 8 more developer resources.'
plans:
- name: Terex Plans Pricing
  plan_count: 3
  slug: terex-plans-pricing
press:
- date: ''
  title: Terex Reports Fourth Quarter and Full-Year 2025 Results
  url: https://investors.terex.com/news/news-details/2026/Terex-Reports-Fourth-Quarter-and-Full-Year-2025-Results/default.aspx
- date: ''
  title: Terex Reports First Quarter 2026 Results
  url: https://www.prnewswire.com/news-releases/terex-reports-first-quarter-2026-results-302759520.html
- date: ''
  title: Terex Names Namita Jindal Chief AI & Data Officer
  url: https://www.prnewswire.com/news-releases/terex-names-namita-jindal-chief-ai--data-officer-302664604.html
- date: ''
  title: Terex and REV Group Complete Merger
  url: https://www.linkedin.com/posts/terex_terex-and-rev-group-complete-merger-activity-7424103040326184960-LMch
- date: ''
  title: Terex Corporation Standardizes 36 Websites ...
  url: https://www.progress.com/customers/terex-corporation-standardizes-sitefinity
random_paper: 32
rate_limits:
- limit_count: 5
  name: Terex Rate Limits
  slug: terex-rate-limits
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 17.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.95
  coverage:
    artifact_dirs: 12
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 17.5
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/terex/terex-2026-06-20T195126.png
security:
- kind: domain-security
  name: Terex Domain Security
  slug: terex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: terex
tags:
- Aerial Work Platforms
- Construction Equipment
- Fleet Management
- Manufacturing
- Materials Processing
- Telematics
- Fortune 500
website: https://www.terex.com/
---
