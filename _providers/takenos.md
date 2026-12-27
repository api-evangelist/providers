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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://takenos.com/blog
- group: auth
  href: https://artifacts.apis.io/takenos/security/takenos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/takenos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://takenos.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.takenos.com/en/
- group: operate
  title: ''
  type: Support
  url: mailto:support@takenos.com
created: '2026-07-17'
description: Takenos is a Latin American fintech offering a digital dollar wallet built for freelancers, remote workers, and businesses who need to receive cross-border payments. It lets users get paid from abroad, hold and save in digital dollars with daily yield, and spend via international (TakeCard) and local (SpicyCard) debit cards plus QR payments. Riding the LATAM stablecoin and onchain-finance wave, it targets remittance friction and local-currency inflation across markets including Argentina and Bolivia. Backed by a $5M seed round (investors include 500 Global). No public developer API is documented; this profile was enriched from public sources.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/takenos.png
layout: provider
modified: '2026-10-06'
name: Takenos
nav: Providers
network: true
overview: 'Takenos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Digital Wallet, and Cross-Border Payments.


  Takenos'' developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.31
      facet: regulatory
      mean: 19.5
      score: 4.1
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.63
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/takenos/takenos-2026-09-02T162437.png
security:
- kind: domain-security
  name: Takenos Domain Security
  slug: takenos-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: takenos
tags:
- Company
- Fintech
- Payments
- Digital Wallet
- Cross-Border Payments
- Remittances
- Stablecoins
- Latin America
website: https://takenos.com
---
