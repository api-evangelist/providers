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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/enechain/security/enechain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enechain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enechain.co.jp/en/about
- group: company
  title: ''
  type: Blog
  url: https://enechain.co.jp/en/news
- group: operate
  title: ''
  type: Support
  url: https://enechain.co.jp/en/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enechain.co.jp/privacy
- group: other
  href: https://artifacts.apis.io/enechain/privacy/enechain-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enechain-privacy-policy.yml
created: '2026-07-17'
description: enechain operates the largest energy exchange in Japan, offering trading opportunities for wholesale electricity and environmental values across an over-the-counter marketplace that connects energy market participants. Headquartered in Tokyo, the company builds energy markets that help buyers and sellers discover prices, manage risk, and trade power and environmental-value products, under the mission "Building Energy Markets, Coloring Our Society." enechain was surfaced in the API Evangelist network as a portfolio company of DCM Ventures; it publishes no public developer API or documentation surface at this time.
image: https://storage.googleapis.com/production-os-assets/assets/01ab44ae-c7d7-467c-bc07-1b359dec7ff8
layout: provider
modified: '2026-07-19'
name: enechain
nav: Providers
network: true
overview: 'enechain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Energy, Energy Trading, and Electricity.


  enechain''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.2
      score: 4.1
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.48
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enechain/enechain-2026-07-25T213326.png
security:
- kind: domain-security
  name: enechain Domain Security
  slug: enechain-domain-security
  summary_line: TLSv1.3 · DMARC
slug: enechain
tags:
- Company
- Enterprise
- Energy
- Energy Trading
- Electricity
- Environmental Value
- Marketplace
- Exchange
- Commodities
- Japan
website: https://enechain.co.jp/en/about
---
