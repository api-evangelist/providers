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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Damensch provides e‑commerce services for men's clothing.
  name: Damensch API
  slug: damensch-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/damensch/llms/damensch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/damensch-llms.txt
- group: agent
  href: https://artifacts.apis.io/damensch/well-known/damensch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/damensch-well-known.yml
- group: other
  href: https://artifacts.apis.io/damensch/hosts/damensch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/damensch-hosts.yml
- group: other
  href: https://artifacts.apis.io/damensch/vendors/damensch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/damensch-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.damensch.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.damensch.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.damensch.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/damensch
- group: auth
  href: https://artifacts.apis.io/damensch/security/damensch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/damensch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.damensch.com
coverage:
  checked: '2026-11-30'
  detail: OpenAPI spec at https://elelem.damensch.com/openapi.json describes LiteLLM API, not Damensch, so no owned contract could be verified.
  evidence:
  - status: 200
    url: https://elelem.damensch.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-30'
description: Damensch is a men’s clothing brand offering a wide range of apparel, including shirts, trousers, jackets, and accessories. The company emphasizes quality fabrics, modern designs, and convenient shopping features such as free shipping, cash on delivery, and easy returns. Based in India, Damensch targets fashion‑forward consumers seeking stylish yet affordable menswear, and maintains an online storefront with detailed product listings and customer support.
image: https://img.damensch.com/damensch/cms-media/about-us/damensch-og.png
layout: provider
modified: '2026-11-30'
name: Damensch
nav: Providers
network: true
overview: 'Damensch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fashion, Menswear, E-Commerce, Clothing, and India.


  Damensch''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 10.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.93
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Damensch Domain Security
  slug: damensch-domain-security
  summary_line: TLSv1.3 · DMARC
slug: damensch
tags:
- Fashion
- Menswear
- E-Commerce
- Clothing
- India
website: https://www.damensch.com
---
