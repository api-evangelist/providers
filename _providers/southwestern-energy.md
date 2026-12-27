---
access_model:
  confidence: low
  gated: private
  gated_source:
  - apis
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Southwestern Energy investor relations portal provides financial data, shareholder information, earnings summaries, SEC filings, and corporate governance information. The investor relations infras
  name: Southwestern Energy Investor Relations API
  provenance: unpublished
  slug: southwestern-energy-investor-relations-api
- description: Following the merger, Expand Energy Corporation's investor relations portal provides access to combined company financial data, earnings releases, SEC filings, and investor presentations for the merge
  name: Expand Energy Investor Relations API
  provenance: unpublished
  slug: expand-energy-investor-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/southwestern-energy/plans/southwestern-energy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/southwestern-energy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/southwestern-energy/rate-limits/southwestern-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/southwestern-energy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/southwestern-energy/finops/southwestern-energy-finops.yml
  title: ''
  type: FinOps
  url: finops/southwestern-energy-finops.yml
- group: auth
  href: https://artifacts.apis.io/southwestern-energy/security/southwestern-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/southwestern-energy-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.expandenergy.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.swn.com
- group: company
  title: ''
  type: Investor Relations
  url: https://ir.swn.com/
- group: other
  title: ''
  type: Expand Energy
  url: https://www.expandenergy.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/southwestern-energy
- group: other
  title: ''
  type: X
  url: https://twitter.com/SWNenergy
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/southwestern-energy/refs/heads/main/json-ld/southwestern-energy-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/southwestern-energy/refs/heads/main/vocabulary/southwestern-energy-vocabulary.yml
created: '2026-03-24'
description: Southwestern Energy Company (SWN) is one of the largest producers of natural gas in the United States, with exploration and production operations focused primarily on the Marcellus and Haynesville shales. In October 2024, Southwestern Energy completed a merger with Expand Energy Corporation (formerly Chesapeake Energy), though the SWN brand and investor relations infrastructure continues to operate under swn.com. As a Fortune 500 energy company, SWN focuses on responsible development of natural gas resources in the Appalachian Basin and Gulf Coast regions.
examples:
- key_count: 10
  name: Southwestern Energy Production Example
  slug: southwestern-energy-production-example
finops:
- has_sources: true
  method: generated
  name: Southwestern Energy Finops
  primary_unit: ''
  service_category: Energy (Upstream Natural Gas)
  slug: southwestern-energy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/southwestern-energy.png
json_schemas:
- name: Southwestern Energy Natural Gas Production Record
  property_count: 10
  slug: southwestern-energy-production
json_structures:
- name: Southwestern Energy Production Structure
  property_count: 0
  slug: southwestern-energy-production-structure
jsonld:
- class_count: 8
  name: Southwestern Energy Context
  property_count: 13
  slug: southwestern-energy-context
layout: provider
modified: '2026-05-02'
name: Southwestern Energy
nav: Providers
network: true
overview: 'Southwestern Energy publishes no API. The 2 entries listed on the [APIs.io](https://apis.io/) network are product areas recorded for completeness, each marked as not an API. Tagged areas include Fortune 500, Natural Gas, Energy, and Oil and Gas.


  The Southwestern Energy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Southwestern Energy''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Southwestern Energy Plans Pricing
  plan_count: 1
  slug: southwestern-energy-plans-pricing
press:
- date: ''
  title: Chesapeake to become top US natural gas producer with ...
  url: https://www.reuters.com/markets/deals/chesapeake-buy-southwestern-energy-74-billion-deal-2024-01-11/
- date: ''
  title: Industry Veterans Unite Operations, Chart Course As ...
  url: https://www.aogr.com/magazine/editors-choice/industry-veterans-unite-operations-chart-course-as-expand-energy
- date: ''
  title: Chesapeake Energy Corporation and Southwestern ...
  url: https://www.prnewswire.com/news-releases/chesapeake-energy-corporation-and-southwestern-energy-company-combination-expected-to-close-in-the-first-week-of-october-302259328.html
- date: ''
  title: tm243657-1_s4 - none - 58.1072356s
  url: https://www.sec.gov/Archives/edgar/data/895126/000110465924029464/tm243657-1_s4.htm
- date: ''
  title: Chesapeake Energy Corp. is buying Southwestern ...
  url: https://www.facebook.com/Investopedia/posts/chesapeake-energy-corp-is-buying-southwestern-energy-co-to-become-the-largest-na/765851035566707/
random_paper: 34
rate_limits:
- limit_count: 1
  name: Southwestern Energy Rate Limits
  slug: southwestern-energy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Southwestern Energy — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: southwestern-energy-jsonschema-spectral-rules
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 13.2
      score: 5.8
      weight: 0.15
    base: 14.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.33
  coverage:
    artifact_dirs: 15
    catalog_earned: 50.7
    catalog_earned_first_party: 0.0
    catalog_gap: 64.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 26.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/southwestern-energy/southwestern-energy-2026-06-20T194233.png
security:
- kind: domain-security
  name: Southwestern Energy Domain Security
  slug: southwestern-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: southwestern-energy
tags:
- Fortune 500
- Natural Gas
- Energy
- Oil and Gas
website: https://www.swn.com
---
