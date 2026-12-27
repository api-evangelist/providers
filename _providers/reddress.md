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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Reddress e‑commerce platform
  name: Reddress GraphQL API
  slug: reddress-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/reddress/llms/reddress-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reddress-llms.txt
- group: agent
  href: https://artifacts.apis.io/reddress/well-known/reddress-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reddress-well-known.yml
- group: other
  href: https://artifacts.apis.io/reddress/hosts/reddress-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reddress-hosts.yml
- group: other
  href: https://artifacts.apis.io/reddress/vendors/reddress-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reddress-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reddress.com/pages/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.reddress.com/pages/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reddress.com/pages/privacy-security
- group: auth
  href: https://artifacts.apis.io/reddress/security/reddress-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reddress-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reddress.com
created: '2026-12-20'
description: Reddress is an online boutique specializing in timeless women's clothing, offering a curated selection of dresses, tops, and accessories. Founded in 2005, the company emphasizes quality fabrics, classic styles, and personalized customer service. The storefront provides free shipping on orders over $150, a range of size options, and seasonal collections that cater to various occasions, from everyday wear to special events. Reddress operates primarily through its e‑commerce website, delivering products across the United States and internationally.
image: http://www.reddress.com/cdn/shop/files/RED_DRESS.png?v=1701969262
layout: provider
modified: '2026-12-20'
name: Reddress
nav: Providers
network: true
overview: 'Reddress is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Reddress'' developer surface includes support and 8 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reddress Domain Security
  slug: reddress-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reddress
tags:
- Company
website: https://www.reddress.com
---
