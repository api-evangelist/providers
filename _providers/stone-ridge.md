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
  href: https://artifacts.apis.io/stone-ridge/security/stone-ridge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stone-ridge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stoneridgeam.com
- group: company
  title: ''
  type: About
  url: https://www.stoneridgeam.com/our-firm
- group: company
  title: ''
  type: Blog
  url: https://www.stoneridgeam.com/insights-education
- group: operate
  title: ''
  type: Support
  url: https://www.stoneridgeam.com/contact
- group: start
  title: ''
  type: Login
  url: https://connect.stoneridgeam.com/login
created: '2026-07-17'
description: Stone Ridge (Stone Ridge Asset Management) is an alternative asset manager founded in 2012 that manages approximately $35 billion across "True Alternatives" — investment strategies designed to be uncorrelated with traditional stocks and bonds — including reinsurance, energy, alternative lending, single-family rentals, opportunistic credit, art, LifeX longevity income, and bitcoin. It is the parent of the digital-asset firm NYDIG and is backed by Ribbit Capital. Stone Ridge serves institutional investors, wealth professionals, and insurance companies and operates a private, authenticated investor/client portal (connect.stoneridgeam.com) rather than a public developer API. As of this enrichment pass no public API, SDK, OpenAPI, or developer documentation surface was found for the firm.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stone-ridge.png
layout: provider
modified: '2026-07-21'
name: Stone Ridge
nav: Providers
network: true
overview: 'Stone Ridge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Asset Management, Alternative Investments, and Investment Management.


  Stone Ridge''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.74
      facet: regulatory
      mean: 16.6
      score: 5.0
      weight: 0.15
    base: 8.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.6
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stone-ridge/stone-ridge-2026-09-02T160918.png
security:
- kind: domain-security
  name: Stone Ridge Domain Security
  slug: stone-ridge-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: stone-ridge
tags:
- Company
- Fintech
- Asset Management
- Alternative Investments
- Investment Management
- Reinsurance
- Digital Assets
website: https://www.stoneridgeam.com
---
