---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/cabot-oil-and-gas/plans/cabot-oil-and-gas-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cabot-oil-and-gas-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cabot-oil-and-gas/rate-limits/cabot-oil-and-gas-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cabot-oil-and-gas-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cabot-oil-and-gas/finops/cabot-oil-and-gas-finops.yml
  title: ''
  type: FinOps
  url: finops/cabot-oil-and-gas-finops.yml
- group: auth
  href: https://artifacts.apis.io/cabot-oil-and-gas/security/cabot-oil-and-gas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cabot-oil-and-gas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coterra.com
- group: company
  title: ''
  type: Investor Relations
  url: https://investors.coterra.com
- group: other
  title: ''
  type: Sustainability
  url: https://www.coterra.com/sustainability/
- group: company
  title: ''
  type: Newsroom
  url: https://www.coterra.com/media/
- group: company
  title: ''
  type: Careers
  url: https://www.coterra.com/careers/
- group: commercial
  title: ''
  type: Legal Notice
  url: https://www.coterra.com/legal-notice/
created: '2026-03-23'
description: Cabot Oil & Gas was an independent oil and gas company engaged in the development, exploitation, exploration, production, and marketing of natural gas and oil properties in the United States. In 2021 it merged with Cimarex Energy to form Coterra Energy, which operates across the Permian Basin, Marcellus Shale, and Anadarko Basin.
finops:
- has_sources: true
  method: generated
  name: Cabot Oil & Gas Finops
  primary_unit: ''
  service_category: Energy / Oil & Gas
  slug: cabot-oil-and-gas-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cabot-oil-and-gas.png
layout: provider
modified: '2026-07-25'
name: Cabot Oil & Gas
nav: Providers
network: true
overview: Cabot Oil & Gas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Oil and Gas, Natural Gas, Coterra, and Company.
plans:
- name: Cabot Oil & Gas Plans Pricing
  plan_count: 0
  slug: cabot-oil-and-gas-plans-pricing
press:
- date: ''
  title: Cabot Oil & Gas Corporation and Cimarex Energy have ...
  url: https://www.linkedin.com/posts/coterra-energy_cabot-oil-gas-corporation-and-cimarex-energy-activity-6849697849010077696-IA6p
- date: ''
  title: Cabot Oil & Gas Corporation provides operational update
  url: https://www.oilandgas360.com/cabot-oil-gas-corporation-provides-operational-update-2/
- date: ''
  title: Cabot Oil & Gas Corporation - $17 Billion Merger with ...
  url: https://www.bakerbotts.com/experience/c/cabot-oil--gas-corporation--17-billion-m
- date: ''
  title: Cabot Oil & Gas and Cimarex Energy Shareholders ...
  url: https://www.prnewswire.com/news-releases/cabot-oil--gas-and-cimarex-energy-shareholders-approve-merger-301388252.html
- date: ''
  title: Cabot Oil & Gas Corp
  url: https://www.reuters.com/company/cabot-oil-gas-corp/
random_paper: 2
rate_limits:
- limit_count: 0
  name: Cabot Oil & Gas Rate Limits
  slug: cabot-oil-and-gas-rate-limits
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.44
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cabot-oil-and-gas/cabot-oil-and-gas-2026-06-20T173833.png
security:
- kind: domain-security
  name: Cabot Oil & Gas Domain Security
  slug: cabot-oil-and-gas-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: cabot-oil-and-gas
tags:
- Energy
- Oil and Gas
- Natural Gas
- Coterra
- Company
- Fortune 1000
website: https://www.coterra.com
---
