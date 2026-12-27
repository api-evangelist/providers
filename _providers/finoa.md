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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://www.finoa.io/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/finoa/security/finoa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/finoa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/finoa/security/finoa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finoa-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.finoa.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.finoa.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.finoa.io/contact
- group: start
  title: ''
  type: Login
  url: https://login.finoa.io/
- group: company
  title: ''
  type: Website
  url: https://www.finoa.io/
- group: other
  href: https://artifacts.apis.io/finoa/privacy/finoa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finoa-privacy-policy.yml
created: '2026-07-17'
description: Finoa is a Berlin-based, BaFin-regulated digital asset infrastructure provider serving institutional investors, asset managers, family offices, venture capital funds, and regulated crypto service providers. Its platform combines qualified custody, in-custody staking, and prime brokerage across 170+ digital assets and 12 Layer-1 networks, with security and governance controls built for institutional and regulatory requirements. Finoa exposes a gated institutional API surface (api.finoa.io) and a client platform (login.finoa.io / app.finoa.io) rather than a public self-serve developer program. Surfaced as a portfolio company of balderton-capital and added to the API Evangelist network for enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/finoa.png
layout: provider
modified: '2026-07-19'
name: Finoa
nav: Providers
network: true
overview: 'Finoa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Assets, Custody, Cryptocurrency, and Staking.


  Finoa''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.2
      facet: regulatory
      mean: 20.6
      score: 19.3
      weight: 0.15
    base: 10.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.54
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/finoa/finoa-2026-07-25T214537.png
security:
- kind: domain-security
  name: Finoa Domain Security
  slug: finoa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Finoa Vulnerability Disclosure
  slug: finoa-vulnerability-disclosure
  summary_line: contact published
slug: finoa
tags:
- Company
- Digital Assets
- Custody
- Cryptocurrency
- Staking
- Prime Brokerage
- Institutional
- Fintech
- Blockchain
website: https://www.finoa.io/
---
