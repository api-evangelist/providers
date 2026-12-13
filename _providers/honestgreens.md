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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/honestgreens/hosts/honestgreens-hosts.yml
  title: ''
  type: Hosts
  url: hosts/honestgreens-hosts.yml
- group: other
  href: https://artifacts.apis.io/honestgreens/vendors/honestgreens-vendors.yml
  title: ''
  type: Vendors
  url: vendors/honestgreens-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.honestgreens.com/en/legal-notice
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
name: Honestgreens
nav: Providers
network: true
overview: 'Honestgreens is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Catering, Real Food, and Spain.


  Honestgreens'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 9.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.21
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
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
  previous_composite: 8.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/honestgreens/honestgreens-2026-12-08T214940.png
security:
- kind: domain-security
  name: Honestgreens Domain Security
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
