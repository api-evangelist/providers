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
- group: commercial
  href: https://artifacts.apis.io/groyyo/plans/groyyo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/groyyo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/groyyo/rate-limits/groyyo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/groyyo-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/groyyo/security/groyyo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groyyo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://groyyo.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://groyyo.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://groyyo.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://groyyo.com/kyc-login
- group: agent
  href: https://artifacts.apis.io/groyyo/llms/groyyo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groyyo-llms.txt
- group: other
  href: https://artifacts.apis.io/groyyo/privacy/groyyo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/groyyo-privacy-policy.yml
coverage:
  checked: '2026-08-22'
  detail: 'Groyyo builds real software — the Groyyo + factory-management Android app and an internal factory ERP — but ships it only as apps to contracted brands and factories, with no developer program behind it: developer.groyyo.com, docs.groyyo.com and api.groyyo.com all 404, the site''s own Next.js route manifest lists no /developers, /docs or /api route, and every /.well-known/ and spec path (openapi.json, swagger.json, /graphql, agent-card.json) returns a true 404 verified against a bogus control path.'
  evidence:
  - status: 404
    url: https://developer.groyyo.com/
  - status: 404
    url: https://docs.groyyo.com/
  - status: 404
    url: https://api.groyyo.com/
  - status: 404
    url: https://groyyo.com/openapi.json
  - status: 404
    url: https://groyyo.com/.well-known/agent-card.json
  - status: 200
    url: https://groyyo.com/
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: Groyyo is a Gurugram, India based B2B manufacturing and supply-chain company for the fashion, apparel and lifestyle industry, founded in July 2021 by Subin Mitra and Pratik Tiwari. It connects global brands with a vetted network of small and mid-sized Asian factories and gives those factories production software — sales-order management, bill-of-materials creation, production tracking, quality control and business reporting — delivered as the Groyyo and Groyyo + mobile apps and an internal factory ERP rather than as a public developer platform. The company also runs sourcing, fabric and consulting lines, plus RFQ and supplier-KYC intake on its own website. As of August 2026 Groyyo publishes no developer portal, no API documentation and no machine-readable API contract on any host it controls.
image: https://groyyo.com/images/logo-black.png
layout: provider
modified: '2026-08-22'
name: Groyyo
nav: Providers
network: true
overview: 'Groyyo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Supply Chain, Apparel, and Fashion.


  Groyyo''s developer surface includes support and 8 more developer resources.'
plans:
- name: Groyyo Plans Pricing
  plan_count: 0
  slug: groyyo-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Groyyo Rate Limits
  slug: groyyo-rate-limits
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 10.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.23
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/groyyo/groyyo-2026-09-02T145638.png
security:
- kind: domain-security
  name: Groyyo Domain Security
  slug: groyyo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: groyyo
tags:
- Company
- Manufacturing
- Supply Chain
- Apparel
- Fashion
- Sourcing
- B2B
- ERP
- Quality Control
- India
website: https://groyyo.com/
---
