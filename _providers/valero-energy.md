---
access_model:
  confidence: low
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
api_count: 1
apis:
- description: 'Valero Energy Corporation SEC filings and financial data available through the SEC EDGAR system. Includes 10-K, 10-Q, earnings releases, and other regulatory filings. Accessible via the SEC EDGAR API '
  name: Valero Energy SEC EDGAR Data
  slug: sec-edgar
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/valero-energy/plans/valero-energy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/valero-energy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/valero-energy/rate-limits/valero-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/valero-energy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/valero-energy/finops/valero-energy-finops.yml
  title: ''
  type: FinOps
  url: finops/valero-energy-finops.yml
- group: auth
  href: https://artifacts.apis.io/valero-energy/security/valero-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valero-energy-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/valero-energy
- group: company
  title: ''
  type: Website
  url: https://www.valero.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investorvalero.com/
- group: other
  title: ''
  type: SECEdgar
  url: https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001035002
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.valero.com/privacy-policy
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/valero-energy/refs/heads/main/vocabulary/valero-energy-vocabulary.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/valero-energy/refs/heads/main/json-schema/valero-energy-refinery-schema.json
created: '2026-03-21'
description: Valero Energy Corporation is the world's largest independent petroleum refiner and a leading producer of low-carbon transportation fuels. Headquartered in San Antonio, Texas, Valero operates 14 petroleum refineries with 3 million barrels per day capacity, 12 ethanol plants, and renewable diesel production facilities across the US, Canada, and UK. The company trades on NYSE as VLO and is a Fortune 100 company.
examples:
- key_count: 2
  name: Valero Energy Refinery Example
  slug: valero-energy-refinery-example
finops:
- has_sources: true
  method: generated
  name: Valero Energy Finops
  primary_unit: ''
  service_category: Energy
  slug: valero-energy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/valero-energy.png
json_schemas:
- name: Valero Energy Financial Result
  property_count: 8
  slug: valero-energy-financial
- name: Valero Refinery
  property_count: 7
  slug: valero-energy-refinery
json_structures:
- name: Valero Energy Refinery Structure
  property_count: 0
  slug: valero-energy-refinery-structure
jsonld:
- class_count: 0
  name: Valero Energy Context
  property_count: 3
  slug: valero-energy-context
layout: provider
modified: '2026-07-25'
name: Valero Energy
nav: Providers
network: true
overview: 'Valero Energy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Petroleum, Refining, Renewable Fuels, and Fortune 100.


  The Valero Energy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: Valero Energy Plans Pricing
  plan_count: 1
  slug: valero-energy-plans-pricing
press:
- date: ''
  title: Valero Energy Corporation - Startups
  url: https://www.startuphub.ai/startups/valero-energy
- date: ''
  title: 'Valero AI Initiatives for 2025: Key Projects, Strategies and ...'
  url: https://enkiai.com/valero-ai-initiatives-for-2025-key-projects-strategies-and-partnerships/
- date: ''
  title: AI at Valero Energy | rudyl.ai
  url: https://www.rudyl.ai/ai-research/companies/valero-energy
- date: ''
  title: Valero Energy Corporation ($VLO)
  url: https://trendspider.com/learning-center/valero-energy-corporation-vlo/
- date: ''
  title: Valero to run refineries up to 95% of capacity in Q2 2026, ...
  url: https://www.reuters.com/business/energy/valero-run-refineries-up-95-capacity-q2-2026-conf-call-2026-04-30/
random_paper: 24
rate_limits:
- limit_count: 1
  name: Valero Energy Rate Limits
  slug: valero-energy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Valero Energy — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: valero-energy-jsonschema-spectral-rules
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 13.2
      score: 5.8
      weight: 0.15
    base: 12.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.1
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.3
    catalog_earned_first_party: 0.0
    catalog_gap: 70.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 7.9
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.1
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
screenshot: https://apis.io/screenshots/valero-energy/valero-energy-2026-06-20T200749.png
security:
- kind: domain-security
  name: Valero Energy Domain Security
  slug: valero-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: valero-energy
tags:
- Energy
- Petroleum
- Refining
- Renewable Fuels
- Fortune 100
- Ethanol
- Renewable Diesel
- Oil and Gas
website: https://www.valero.com/
---
