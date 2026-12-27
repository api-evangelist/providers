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
  href: https://artifacts.apis.io/blazinggriffin/hosts/blazinggriffin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blazinggriffin-hosts.yml
- group: other
  href: https://artifacts.apis.io/blazinggriffin/vendors/blazinggriffin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blazinggriffin-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.blazinggriffin.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.blazinggriffin.com/leadership/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BlazingGriffin
- group: auth
  href: https://artifacts.apis.io/blazinggriffin/security/blazinggriffin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blazinggriffin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.blazinggriffin.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.blazinggriffin.com/who-we-are/
- group: docs
  title: ''
  type: APIReference
  url: https://www.blazinggriffin.com/games/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.blazinggriffin.com/sign-up/
- group: operate
  title: ''
  type: Support
  url: https://www.blazinggriffin.com/get-in-touch/
- group: company
  title: ''
  type: Blog
  url: https://www.blazinggriffin.com/post/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blazinggriffin.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blazinggriffin.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/blazinggriffin/terms/blazinggriffin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blazinggriffin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blazinggriffin/privacy/blazinggriffin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blazinggriffin-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/blazinggriffin/data-license/blazinggriffin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blazinggriffin-data-license.yml
coverage:
  checked: '2026-09-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: 0
    url: https://api.blazinggriffin.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-29'
description: Blazing Griffin is an independent digital entertainment studio based in Glasgow, United Kingdom. Founded in 2011, the company creates video games, film and television productions, and high‑end post‑production services. It focuses on storytelling across multiple media platforms, offering services such as game development, visual effects, grading theatre, and picture production. The studio emphasizes innovative narrative experiences and collaborates with major IP creators, positioning itself as a trusted partner in the creative industry.
image: https://www.blazinggriffin.com/wp-content/uploads/2026/08/BG-default-social.png
layout: provider
modified: '2026-09-29'
name: Blazinggriffin
nav: Providers
network: true
overview: 'Blazinggriffin is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Film, Post‑Production, and Glasgow.


  Blazinggriffin''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 12 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 18.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.66
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 51.8
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 17.7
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blazinggriffin/blazinggriffin-2026-11-03T121909.png
security:
- kind: domain-security
  name: Blazinggriffin Domain Security
  slug: blazinggriffin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blazinggriffin
tags:
- Company
- Gaming
- Film
- Post‑Production
- Glasgow
website: https://www.blazinggriffin.com
---
