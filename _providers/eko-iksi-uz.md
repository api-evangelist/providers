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
api_count: 1
apis:
- description: Machine-readable API documentation for EKO-IKSI Clinic via MCP endpoint.
  name: EKO-IKSI MCP
  slug: eko-iksi-mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/eko-iksi-uz/llms/eko-iksi-uz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eko-iksi-uz-llms.txt
- group: other
  href: https://artifacts.apis.io/eko-iksi-uz/hosts/eko-iksi-uz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eko-iksi-uz-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://eko-iksi.uz/news/
- group: auth
  href: https://artifacts.apis.io/eko-iksi-uz/security/eko-iksi-uz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eko-iksi-uz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eko-iksi.uz/
- group: docs
  title: ''
  type: Documentation
  url: https://eko-iksi.uz/mcp-docs/
- group: company
  title: ''
  type: Blog
  url: https://eko-iksi.uz/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://eko-iksi.uz/price/
- group: start
  title: ''
  type: GettingStarted
  url: https://eko-iksi.uz/about/
- group: operate
  title: ''
  type: Support
  url: https://eko-iksi.uz/contacts/
coverage:
  checked: '2026-11-06'
  detail: MCP endpoint requires POST JSON-RPC which cannot be used, blocking contract retrieval.
  evidence:
  - status: 405
    url: https://eko-iksi.uz/mcp
  reason: auth-required
  state: gated
created: '2026-11-06'
description: EKO-IKSI Clinic is a leading reproductive medicine center in Tashkent, Uzbekistan, offering advanced IVF (EKO), ICSI (IKSI) and infertility treatments. With over 15 years of experience, the clinic provides personalized care, modern laboratory facilities, and a high success rate, serving families seeking to overcome infertility.
image: https://eko-iksi.uz/og-image.png
layout: provider
modified: '2026-11-06'
name: EKO-IKSI Clinic
nav: Providers
network: true
overview: 'EKO-IKSI Clinic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Reproductive Medicine, IVF, ICSI, and Uzbekistan.


  EKO-IKSI Clinic''s developer surface includes documentation, engineering blog, pricing, getting-started guide, support, and 5 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 13.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - uzbekistan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EKO-IKSI Clinic Domain Security
  slug: eko-iksi-uz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eko-iksi-uz
tags:
- Healthcare
- Reproductive Medicine
- IVF
- ICSI
- Uzbekistan
website: https://eko-iksi.uz/
---
