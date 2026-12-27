---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/involve-media/plans/involve-media-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/involve-media-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/involve-media/llms/involve-media-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/involve-media-llms.txt
- group: other
  href: https://artifacts.apis.io/involve-media/hosts/involve-media-hosts.yml
  title: ''
  type: Hosts
  url: hosts/involve-media-hosts.yml
- group: other
  href: https://artifacts.apis.io/involve-media/vendors/involve-media-vendors.yml
  title: ''
  type: Vendors
  url: vendors/involve-media-vendors.yml
- group: auth
  href: https://artifacts.apis.io/involve-media/security/involve-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/involve-media-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://involve.media/
- group: company
  title: ''
  type: Blog
  url: https://involve.media/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://involve.media/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://involve.media/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://involve.media/privacy
coverage:
  checked: '2026-11-12'
  detail: The provider's website offers human‑readable pricing and service pages but publishes no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://involve.media/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Involve Media is a Belleville, Ontario based digital agency offering website design, hosting, local SEO, Google Business Profile management, social media, and ongoing support for small businesses across Canada. Founded by Stephen Osmond, the company emphasizes straightforward pricing, AI‑enhanced workflows, and personalized service without long contracts.
image: https://involve.media/assets/images/involve-media-inc-logo.png
layout: provider
modified: '2026-11-12'
name: Involve Media
nav: Providers
network: true
overview: 'Involve Media is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Agency, Web Design, SEO, Hosting, and Canada.


  Involve Media''s developer surface includes engineering blog, pricing, and 8 more developer resources.'
plans:
- name: Involve Media Plans Pricing
  plan_count: 19
  slug: involve-media-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/involve-media/involve-media-2026-12-08T221132.png
security:
- kind: domain-security
  name: Involve Media Domain Security
  slug: involve-media-domain-security
  summary_line: TLSv1.3 · DMARC
slug: involve-media
tags:
- Digital Agency
- Web Design
- SEO
- Hosting
- Canada
website: https://involve.media/
---
