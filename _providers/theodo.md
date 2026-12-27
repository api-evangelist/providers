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
  href: https://artifacts.apis.io/theodo/hosts/theodo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theodo-hosts.yml
- group: other
  href: https://artifacts.apis.io/theodo/vendors/theodo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theodo-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.theodo.com/secteur/media
- group: company
  title: ''
  type: Website
  url: https://www.theodo.com/
- group: auth
  href: https://artifacts.apis.io/theodo/security/theodo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theodo-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.theodo.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/theodo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theodo.com/en-fr/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theodo.com/mentions-legales
- group: company
  title: ''
  type: Careers
  url: https://jobs.lever.co/theodo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/theodo/
coverage:
  checked: '2026-11-24'
  detail: Theodo is a Paris software consultancy that builds products for clients; theodo.com publishes no API docs, llms.txt or contract, and api.theodo.com does not resolve.
  evidence:
  - status: 200
    url: https://www.theodo.com/
  - status: 404
    url: https://www.theodo.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Theodo is a technology consultancy headquartered in Paris that designs and builds digital products, web and mobile applications, data and AI platforms for clients in banking, luxury, media and other industries, with offices in France, the UK and Morocco. It publishes a blog, white papers, tech radars, talks and podcasts, and open-source projects on GitHub, but offers no public API or developer program of its own.
image: https://cdn.prod.website-files.com/6807c26199de0ea49931558a/69429fb49dc55754a2263e72_Screenshot%202025-12-17%20at%2013.18.51.png
layout: provider
modified: '2026-11-24'
name: Theodo
nav: Providers
network: true
overview: 'Theodo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, Software Development, Digital Products, and Artificial Intelligence.


  Theodo''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 9.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.72
  coverage:
    artifact_dirs: 7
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
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Theodo Domain Security
  slug: theodo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: theodo
tags:
- Company
- Consulting
- Software Development
- Digital Products
- Artificial Intelligence
- France
website: https://www.theodo.com/
---
