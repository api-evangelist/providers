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
  href: https://artifacts.apis.io/wantd/hosts/wantd-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wantd-hosts.yml
- group: auth
  href: https://artifacts.apis.io/wantd/security/wantd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wantd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://getwantd.com
coverage:
  checked: '2026-12-24'
  detail: WANTD is a consumer streetwear marketplace app (Google Play listing last updated Jun 27, 2024) whose Webflow site getwantd.com now fails the TLS handshake after its http 301, and neither the live record nor the archived site links any developer, API or partner-integration surface.
  evidence:
  - status: 301
    url: http://getwantd.com
  - status: 0
    url: https://getwantd.com
  - status: 200
    url: https://play.google.com/store/apps/details?id=com.wantd.app
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: WANTD is a Los Angeles direct-to-consumer marketplace and influencer network for streetwear, fashion and footwear brands, founded in 2021 and backed by Y Combinator (Winter 2022). It sells through a mobile app (WANTD - Buy, Sell, Collect) with live shopping, marketplace and auction channels plus order fulfillment for partner brands. It publishes no developer program, API documentation or machine-readable API contract.
layout: provider
modified: '2026-12-24'
name: WANTD
nav: Providers
network: true
overview: WANTD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, E-Commerce, Fashion, and Live Commerce.
random_paper: 22
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.41
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WANTD Domain Security
  slug: wantd-domain-security
  summary_line: DMARC
slug: wantd
tags:
- Company
- Marketplace
- E-Commerce
- Fashion
- Live Commerce
- Influencer Marketing
- Consumer App
website: http://getwantd.com
---
