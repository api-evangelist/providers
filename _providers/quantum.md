---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/quantum/security/quantum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quantums.com.sa
- group: start
  title: ''
  type: Login
  url: https://app.one.quantums.com.sa
- group: commercial
  href: https://artifacts.apis.io/quantum/plans/quantum-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quantum-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quantum/rate-limits/quantum-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quantum-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/quantum/llms/quantum-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quantum-llms.txt
coverage:
  checked: '2026-08-12'
  detail: Quantum's only API surface is an /apikeys screen inside the login-gated Quantum One tenant app at app.one.quantums.com.sa; the marketing site is a single WordPress page with no developer section, and every contract and /.well-known path 404s on all four Quantum hosts.
  evidence:
  - status: 200
    url: https://app.one.quantums.com.sa/apikeys
  - status: 404
    url: https://quantums.com.sa/openapi.json
  - status: 404
    url: https://quantums.com.sa/.well-known/api-catalog
  - status: 404
    url: https://app.one.quantums.com.sa/.well-known/agent-card.json
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: Quantum is a Saudi Arabian advertising-technology (adtech) enabler that bridges online publishers and advertisers with data and technology. Its Quantum One omnichannel platform connects online and offline retail experiences across programmatic ads, in-app media buying, e-sampling, on-ground activations, influencer marketing, and out-of-home media, with goal-attainment tracking, ROI measurement, customer-engagement analytics, and conversion-rate analysis. As of this enrichment pass the company publishes no public developer API, documentation, or developer portal; the Quantum One tenant application does carry an API-key management screen, so the platform issues keys to signed-in customers, but no contract, reference, or machine-readable spec is published anywhere.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quantum.png
layout: provider
modified: '2026-08-12'
name: Quantum
nav: Providers
network: true
overview: Quantum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Marketing, and Programmatic.
plans:
- name: Quantum Plans Pricing
  plan_count: 0
  slug: quantum-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Quantum Rate Limits
  slug: quantum-rate-limits
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 7.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.4
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quantum/quantum-2026-09-02T152618.png
security:
- kind: domain-security
  name: Quantum Domain Security
  slug: quantum-domain-security
  summary_line: TLSv1.3 · DMARC
slug: quantum
tags:
- Company
- Advertising
- AdTech
- Marketing
- Programmatic
- Omnichannel
- Retail Media
- Saudi Arabia
website: https://quantums.com.sa
---
