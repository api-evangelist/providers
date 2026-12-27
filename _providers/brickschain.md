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
- group: other
  href: https://artifacts.apis.io/brickschain/hosts/brickschain-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brickschain-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brickschain.tech/Terms-and-Condition.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brickschain.tech/Privacy-Policy.html
- group: auth
  href: https://artifacts.apis.io/brickschain/security/brickschain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brickschain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brickschain.tech
- group: commercial
  href: https://artifacts.apis.io/brickschain/terms/brickschain-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brickschain-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brickschain/privacy/brickschain-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brickschain-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/brickschain/data-license/brickschain-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brickschain-data-license.yml
coverage:
  checked: '2026-10-03'
  detail: OpenAPI endpoint returned HTML page instead of a machine‑readable spec, indicating the docs are rendered via JavaScript.
  evidence:
  - status: 200
    url: https://www.brickschain.tech/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-03'
description: Brickschain provides a blockchain-based fractional ownership platform for real estate in India, enabling investors to buy and trade shares of property assets with regulatory backing. The platform offers a transparent, secure ledger for property transactions, targeting high returns and democratizing access to real estate investments.
layout: provider
modified: '2026-10-03'
name: Brickschain
nav: Providers
network: true
overview: Brickschain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Blockchain, Fractional Ownership, Investment, and India.
random_paper: 33
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brickschain/brickschain-2026-11-03T122601.png
security:
- kind: domain-security
  name: Brickschain Domain Security
  slug: brickschain-domain-security
  summary_line: TLSv1.3 · DMARC
slug: brickschain
tags:
- Real Estate
- Blockchain
- Fractional Ownership
- Investment
- India
website: https://www.brickschain.tech
---
