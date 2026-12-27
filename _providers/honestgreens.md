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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/honestgreens/well-known/honestgreens-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/honestgreens-well-known.yml
- group: operate
  title: ''
  type: Support
  url: https://support.honestgreens.com/hc/en-gb
- group: other
  href: https://artifacts.apis.io/honestgreens/hosts/honestgreens-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/honestgreens-hosts.yml
- group: other
  href: https://artifacts.apis.io/honestgreens/vendors/honestgreens-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/honestgreens-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.honestgreens.comlegal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.honestgreens.com/en/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.honestgreens.com/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/honestgreens
- group: auth
  href: https://artifacts.apis.io/honestgreens/security/honestgreens-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honestgreens-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.honestgreens.com/en/
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: 525
    url: https://api.honestgreens.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Honestgreens is a restaurant and catering brand based in Spain, operating a chain of locations offering chef‑driven real food, specialty coffee and sustainable menu options. The company emphasizes a community‑focused loyalty program, seasonal ingredients, and a digital app for ordering and rewards. Their public website provides menus, restaurant locations, catering services, partnership information, and corporate story, confirming the brand’s identity and online presence.
image: https://www.honestgreens.com/img/thumbnailSeo.jpg
layout: provider
modified: '2026-12-03'
name: Honest Greens
nav: Providers
network: true
overview: 'Honest Greens is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Catering, Real Food, and Spain.


  Honest Greens'' developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 10.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 10.3
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/honestgreens/honestgreens-2026-12-08T214940.png
security:
- kind: domain-security
  name: Honest Greens Domain Security
  slug: honestgreens-domain-security
  summary_line: TLSv1.3 · DMARC
slug: honestgreens
tags:
- Company
- Restaurant
- Catering
- Real Food
- Spain
website: https://www.honestgreens.com/en/
---
