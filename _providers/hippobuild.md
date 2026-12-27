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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/hippobuild/hosts/hippobuild-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hippobuild-hosts.yml
- group: auth
  href: https://artifacts.apis.io/hippobuild/security/hippobuild-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hippobuild-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hippo.build
- group: company
  title: ''
  type: Blog
  url: https://hippo.build/blog/
- group: operate
  title: ''
  type: Support
  url: https://hippo.build/contacto/
- group: operate
  title: ''
  type: HelpCenter
  url: https://hippo.build/faqs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hippo.build/terminos-y-condiciones-hippo-build-s-a-s/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hippo.build/politica-de-privacidad/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hippo-build/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@hippobuild
coverage:
  checked: '2026-12-16'
  detail: hippo.build is a WordPress marketing site for a construction-materials procurement platform with no developer, docs or API link anywhere on it; app.hippo.build answers 404 at its root, api.hippo.build does not resolve, and the only JSON surface is the stock WordPress /wp-json/ CMS endpoint, which is not a HippoBuild product API.
  evidence:
  - status: 200
    url: https://hippo.build
  - status: 404
    url: https://app.hippo.build/
  - status: 200
    url: https://hippo.build/wp-json/
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: HippoBuild (Hippo Build S.A.S.) is a Bogotá, Colombia-based construction-technology company backed by Y Combinator. Its digital platform helps builders and construction companies in Latin America automate the wholesale purchasing and supply of construction materials, connecting them directly with manufacturers, using predictive data models to anticipate material needs and aggregate group demand for better prices, and offering an ERP for construction firms, a materials catalog and financing options. No public developer API or documentation is advertised on its website.
image: https://hippo.build/wp-content/uploads/2020/08/hippobuild-logo.svg
layout: provider
modified: '2026-12-16'
name: HippoBuild
nav: Providers
network: true
overview: 'HippoBuild is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Construction Materials, Procurement, and ERP.


  HippoBuild''s developer surface includes engineering blog, support, YouTube channel, and 7 more developer resources.'
plans:
- name: HippoBuild Plans Pricing
  plan_count: 0
  slug: hippobuild-plans-pricing
random_paper: 32
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HippoBuild Domain Security
  slug: hippobuild-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hippobuild
tags:
- Company
- Construction
- Construction Materials
- Procurement
- ERP
- Marketplace
- Latin America
- Colombia
website: https://hippo.build
---
