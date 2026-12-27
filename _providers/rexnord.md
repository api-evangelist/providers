---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/rexnord/security/rexnord-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rexnord-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rexnord
- group: company
  title: ''
  type: Website
  url: https://www.rexnord.com
- group: company
  title: ''
  type: Website
  url: https://www.regalrexnord.com
created: '2026-03-24'
description: Rexnord was a global industrial company headquartered in Milwaukee, Wisconsin, with two strategic platforms — Process and Motion Control (bearings, couplings, gear drives, industrial chain, and conveyor systems) and Water Management (plumbing components for commercial, industrial, municipal, and institutional settings). In 2021, Rexnord's Process and Motion Control segment merged with Regal Beloit to form Regal Rexnord Corporation, while the water management business was acquired by Zurn Elkay. Rexnord does not offer a public developer API or data services.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rexnord.png
json_schemas:
- name: Rexnord Industrial Product
  property_count: 10
  slug: rexnord-product
jsonld:
- class_count: 18
  name: Rexnord Context
  property_count: 0
  slug: rexnord-context
layout: provider
modified: '2026-05-02'
name: Rexnord
nav: Providers
network: true
overview: 'Rexnord is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Industrial Manufacturing, Motion Control, Water Management, Bearings, and Couplings.


  The Rexnord catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
press:
- date: ''
  title: How Regal Rexnord uses AI for digital transformation
  url: https://www.linkedin.com/posts/nbizman_powertobuild-cms-digitalexperience-activity-7358162404347695111-OVIr
- date: ''
  title: REGAL REXNORD ANNOUNCES PARTICIPATION AT ...
  url: https://www.prnewswire.com/news-releases/regal-rexnord-announces-participation-at-upcoming-conference-302764783.html
- date: ''
  title: Rashida Hodge of Microsoft and Gerben Bakker of Hubbell ...
  url: https://investors.regalrexnord.com/investors/ir-news/press-release-details/2025/Rashida-Hodge-of-Microsoft-and-Gerben-Bakker-of-Hubbell-Join-Regal-Rexnord-Board-of-Directors/default.aspx
- date: ''
  title: How AI Helped Regal Rexnord Streamline Global Supply ...
  url: https://www.salesforce.com/news/stories/regal-rexnord-agentforce-optimizes-supply-chain/
- date: ''
  title: Regal Rexnord Q1 2026 results, EPS guidance held
  url: https://www.stocktitan.net/sec-filings/RRX/8-k-regal-rexnord-corp-reports-material-event-31cbc937a3d0.html
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Rexnord — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rexnord-jsonschema-spectral-rules
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 9.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 38.3
    catalog_earned_first_party: 0.0
    catalog_gap: 76.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.9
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
screenshot: https://apis.io/screenshots/rexnord/rexnord-2026-06-20T193129.png
security:
- kind: domain-security
  name: Rexnord Domain Security
  slug: rexnord-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rexnord
tags:
- Industrial Manufacturing
- Motion Control
- Water Management
- Bearings
- Couplings
- Fortune 1000
website: https://www.rexnord.com
---
