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
- group: auth
  href: https://artifacts.apis.io/naroiq/security/naroiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naroiq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.naroiq.com/
- group: company
  title: ''
  type: Blog
  url: https://www.naroiq.com/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.naroiq.com/privacy-policy
- group: other
  title: ''
  type: Imprint
  url: https://www.naroiq.com/imprint
- group: other
  title: ''
  type: Governance
  url: https://www.naroiq.com/governance
- group: company
  title: ''
  type: Careers
  url: https://join.com/companies/naroiqcom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/naroiq/
- group: other
  href: https://artifacts.apis.io/naroiq/privacy/naroiq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/naroiq-privacy-policy.yml
created: '2026-07-17'
description: NaroIQ is a European ETF issuance and infrastructure platform that lets capital management companies and ETF initiators launch and operate their own exchange-traded funds while retaining control over their value chain. It acts as a single coordination layer across the full ETF lifecycle — fund setup, basket and portfolio composition file (PCF) management, intraday indicative net asset value (iNAV) calculation, an in-house indexing engine, optional portfolio management, and end-to-end regulatory compliance under Germany's BaFin and the EU's ESMA regimes. The company is a General Catalyst portfolio company based in Europe. As of this enrichment pass NaroIQ publishes no public API, SDK, developer portal, or machine discovery surface (no /.well-known/*, no llms.txt); this profile captures the company identity and published web properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/naroiq.png
layout: provider
modified: '2026-07-20'
name: NaroIQ
nav: Providers
network: true
overview: 'NaroIQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ETFs, Exchange-Traded Funds, Fund Infrastructure, and Asset Management.


  NaroIQ''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.4
      facet: regulatory
      mean: 20.6
      score: 4.6
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.98
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/naroiq/naroiq-2026-08-07T184641.png
security:
- kind: domain-security
  name: NaroIQ Domain Security
  slug: naroiq-domain-security
  summary_line: TLSv1.3 · DMARC
slug: naroiq
tags:
- Company
- ETFs
- Exchange-Traded Funds
- Fund Infrastructure
- Asset Management
- Financial Services
- Fintech
- Indexing
- Regulatory Compliance
- Europe
website: https://www.naroiq.com/
---
