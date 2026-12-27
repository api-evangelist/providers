---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Subscriber-only data API delivering bond liquidity and settlement-derived data per ISIN segment, authenticated with mutual TLS plus a signed access token; the swagger specification is available to cli
  name: Euroclear LiquidityDrive API
  slug: liquiditydrive
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/euroclear/hosts/euroclear-hosts.yml
  title: ''
  type: Hosts
  url: hosts/euroclear-hosts.yml
- group: other
  href: https://artifacts.apis.io/euroclear/vendors/euroclear-vendors.yml
  title: ''
  type: Vendors
  url: vendors/euroclear-vendors.yml
- group: auth
  href: https://artifacts.apis.io/euroclear/security/euroclear-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/euroclear-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://euroclear.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://cf.euroclear.com/helpandsupport/en/apps---euroclear.html
coverage:
  checked: '2026-11-24'
  detail: Euroclear publishes no developer portal; www.euroclear.com sits behind a Cloudflare 403 challenge and the only public API document, the LiquidityDrive client guide, says its swagger file is "available upon request" to subscribing clients using mutual-TLS credentials.
  evidence:
  - status: 403
    url: https://www.euroclear.com/
  - status: 200
    url: https://www.euroclear.com/content/dam/euroclear/Campaigns/Innovation/EIS/LiquidityDataSamples/OP3256%20Euroclear%20LiquidityDrive%20client%20user%20guide
  - status: 404
    url: https://developer.euroclear.com/
  - status: 400
    url: https://api.euroclear.com/
  reason: customer-only-docs
  state: gated
created: '2026-11-24'
description: Euroclear is the Brussels-based financial market infrastructure group operating the international central securities depository Euroclear Bank and national CSDs across Belgium, France, the Netherlands, Finland, Sweden and the UK & Ireland, providing settlement, custody, collateral management and fund services. Its client-facing data products, such as Euroclear LiquidityDrive, are delivered over subscriber-only APIs whose specifications are shared on request.
layout: provider
modified: '2026-11-24'
name: Euroclear
nav: Providers
network: true
overview: Euroclear is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Market Infrastructure, Securities Settlement, Central Securities Depository, and Custody.
random_paper: 2
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 10.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.55
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Euroclear Authentication
  slug: euroclear-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Euroclear Domain Security
  slug: euroclear-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: euroclear
tags:
- Company
- Financial Market Infrastructure
- Securities Settlement
- Central Securities Depository
- Custody
- Collateral Management
- Capital Markets
website: https://euroclear.com/
---
