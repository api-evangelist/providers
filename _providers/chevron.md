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
artifact_total: 11
common:
- group: auth
  href: https://artifacts.apis.io/chevron/security/chevron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chevron-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chevron
- group: company
  title: ''
  type: Website
  url: https://www.chevron.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://chevroncorp.gcs-web.com/
- group: company
  title: ''
  type: Careers
  url: https://careers.chevron.com/
- group: operate
  title: ''
  type: ContactSupplier
  url: https://www.chevron.com/who-we-are/contact
- group: operate
  title: Chevron Invoice and Payment Status (CIPS)
  type: SupplierPaymentStatus
  url: https://invoicestatus.chevron.com
- group: other
  title: ''
  type: Sustainability
  url: https://www.chevron.com/sustainability
- group: company
  title: ''
  type: Newsroom
  url: https://www.chevron.com/newsroom
- group: other
  title: ''
  type: Operations
  url: https://www.chevron.com/operations
- group: other
  title: ''
  type: Brands
  url: https://www.chevron.com/who-we-are/our-brands
- group: other
  title: ''
  type: TexacoBrand
  url: https://www.texaco.com
- group: other
  title: ''
  type: CaltexBrand
  url: https://www.caltex.com
- group: other
  title: ''
  type: ChevronTechnologyVentures
  url: https://www.chevron.com/technology/technology-ventures
- group: other
  title: BusinessSegments
  type: BusinessSegments
  url: ''
- group: other
  title: Brands
  type: Brands
  url: ''
created: '2026-03-21'
description: Chevron Corporation is one of the world's largest integrated energy companies, with operations across upstream exploration and production, downstream refining and marketing, and the production and transportation of crude oil, natural gas, refined fuels, lubricants, petrochemicals, and renewable fuels. Chevron is headquartered in Houston, Texas, and operates globally under brands including Chevron, Texaco, and Caltex. Chevron does not currently publish a public consumer-facing developer API; supplier and partner integrations are handled through the Chevron Invoice and Payment Status (CIPS) system and the Supplier Relations channels, and investors and stakeholders are served through corporate, sustainability, and IR websites.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chevron.png
layout: provider
modified: '2026-04-23'
name: Chevron
nav: Providers
network: true
overview: Chevron is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Caltex, Chemicals, Crude Oil, Downstream, and Energy.
press:
- date: ''
  title: 'Intelligent operations in action: By using data from drones ...'
  url: https://www.facebook.com/Chevron/posts/intelligent-operations-in-action-by-using-data-from-drones-and-ai-anthony-and-hi/1385875790244274/
- date: ''
  title: Chevron uses AI to bring reliable energy to data centers
  url: https://www.chevron.com/newsroom/2025/q1/chevron-uses-ai-to-bring-reliable-energy-to-data-centers
- date: ''
  title: Honeywell and Chevron Collaborate on AI-Assisted ...
  url: https://www.honeywell.com/us/en/press/2024/10/honeywell-and-chevron-collaborate-on-ai-assisted-solutions-for-refining-processes
- date: ''
  title: As the use of AI grows, so does the need for energy to ...
  url: https://www.facebook.com/Chevron/posts/as-the-use-of-ai-grows-so-does-the-need-for-energy-to-power-data-centers-america/1159771336188055/
- date: ''
  title: Chevron Picks Texas for First AI Data Center Power Project
  url: https://energynow.com/2025/11/chevron-picks-texas-for-first-ai-data-center-power-project/
random_paper: 37
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.16
  coverage:
    artifact_dirs: 7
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chevron/chevron-2026-06-20T174311.png
security:
- kind: domain-security
  name: Chevron Domain Security
  slug: chevron-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chevron
tags:
- Caltex
- Chemicals
- Crude Oil
- Downstream
- Energy
- Fortune 500
- Houston
- Integrated Energy
- LNG
- Lubricants
- Natural Gas
- Petroleum
- Refining
- Renewable Fuels
- Texaco
- Upstream
- Oil and Gas
use_cases:
- name: Crude Oil Production
- name: Natural Gas Production
- name: Refining and Petroleum Products
- name: Retail Fuel Marketing
- name: Lubricants Manufacturing
- name: Renewable Fuels Production
- name: LNG Export
- name: Carbon Capture and Storage
- name: Hydrogen Production
- name: Energy Technology Investment
website: https://www.chevron.com
---
