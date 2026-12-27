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
- description: Developer documentation for HMD Global services (none publicly documented).
  name: HMD Global API
  slug: hmd-global-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.hmd.com/en_int/compliance
- group: other
  href: https://artifacts.apis.io/hmd-global/hosts/hmd-global-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hmd-global-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.hmd.com/en_int/press
- group: auth
  href: https://artifacts.apis.io/hmd-global/security/hmd-global-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hmd-global-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hmd-global/security/hmd-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hmd-global-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hmd.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.hmd.com/en_int
- group: company
  title: ''
  type: About
  url: https://www.hmd.com/en_int/about
- group: company
  title: ''
  type: Blog
  url: https://www.hmd.com/en_int/blog
- group: operate
  title: ''
  type: Support
  url: https://www.hmd.com/en_int/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hmd.com/privacy/hmd-global-privacy-policy-for-products-and-services/online-stores-websites-and-newsletter-supplement
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hmd.com/privacy/hmd-global-privacy-policy-for-products-and-services/nokia-phones-account-and-community-supplement
coverage:
  checked: '2026-12-03'
  detail: HMD Global provides mobile phones and services but does not expose a public API surface.
  evidence:
  - status: 200
    url: https://www.hmd.com
  reason: not-a-software-company
  state: none
created: '2026-12-03'
description: HMD Global designs, manufactures and markets mobile phones under the Nokia brand, offering a range of feature phones and smartphones. Based in Espoo, Finland, the company emphasizes sustainability, social responsibility, and accessibility, with over 450 million devices sold worldwide. It provides information on products, support, corporate news, and compliance through its multilingual website.
image: https://cdn.sanity.io/images/nsyec4mj/production/5a362021458ad218ed705afa48b3d9fa7a6ce0f3-2400x1260.png?w=1200
layout: provider
modified: '2026-12-03'
name: HMD Global
nav: Providers
network: true
overview: 'HMD Global is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mobile, Phone, Nokia, Finland, and Sustainability.


  HMD Global''s developer surface includes documentation, engineering blog, support, and 9 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 15.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hmd-global/hmd-global-2026-12-08T214825.png
security:
- kind: domain-security
  name: HMD Global Domain Security
  slug: hmd-global-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: HMD Global Trust Center
  slug: hmd-global-trust-center
  summary_line: ISO 27001, GDPR
slug: hmd-global
tags:
- Mobile
- Phone
- Nokia
- Finland
- Sustainability
website: https://www.hmd.com
---
