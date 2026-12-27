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
- description: Suweka provides eCommerce and web development services; its API surface is not publicly documented.
  name: Suweka API
  slug: suweka-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/suweka/hosts/suweka-hosts.yml
  title: ''
  type: Hosts
  url: hosts/suweka-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://suweka.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://suweka.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://suweka.com/team
- group: company
  title: ''
  type: Blog
  url: https://suweka.com/blog
- group: auth
  href: https://artifacts.apis.io/suweka/security/suweka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suweka-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://suweka.com
- group: other
  title: ''
  type: Image
  url: https://suweka.com/images/suweka-logo.png
coverage:
  checked: '2026-12-14'
  detail: The provider's website offers no public API documentation or machine‑readable contract despite having a live site.
  evidence:
  - status: 200
    url: https://suweka.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Suweka is a Kenyan eCommerce and website development agency that builds online stores, professional business websites, and mobile applications. They help businesses launch and grow their online presence with custom web solutions, SEO, and ongoing support, focusing on the Kenyan market and beyond.
image: https://suweka.com/public/images/homepage-screenshot.jpg
layout: provider
modified: '2026-12-14'
name: Suweka
nav: Providers
network: true
overview: 'Suweka is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Web Development, Kenya, and Digital Agency.


  Suweka''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 9.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.02
  coverage:
    artifact_dirs: 7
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
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - kenya
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Suweka Domain Security
  slug: suweka-domain-security
  summary_line: TLSv1.3 · DMARC
slug: suweka
tags:
- Company
- E-Commerce
- Web Development
- Kenya
- Digital Agency
website: https://suweka.com
---
