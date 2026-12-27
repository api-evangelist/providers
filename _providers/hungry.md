---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://specials.tryhungry.com/press
- group: auth
  href: https://artifacts.apis.io/hungry/security/hungry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hungry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryhungry.com/
- group: company
  title: ''
  type: About
  url: https://tryhungry.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://tryhungry.com/contact
- group: start
  title: ''
  type: Login
  url: https://tryhungry.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryhungry.com/terms-and-privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryhungry.com/terms-and-privacy
- group: company
  title: ''
  type: Press
  url: https://tryhungry.com/press/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tryhungry
- group: operate
  href: https://artifacts.apis.io/hungry/changelog/hungry-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hungry-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://tryhungry.github.io/techreleasenotes/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tryhungry/
- group: company
  title: ''
  type: Careers
  url: https://tryhungry.com/careers
- group: commercial
  href: https://artifacts.apis.io/hungry/plans/hungry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hungry-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hungry/llms/hungry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hungry-llms.txt
- group: agent
  href: https://artifacts.apis.io/hungry/well-known/hungry-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/hungry-well-known.yml
coverage:
  checked: '2026-08-22'
  detail: HUNGRY runs a real engineering org and a private API at api.tryhungry.com behind Cloudflare, but ships software only as an end-user product — the platform is sold as catering, not as a contract; api.tryhungry.com returns a plain-text "404 page not found" on /openapi.json, /swagger.json, /api-docs, /graphql and every /.well-known/ path, and the public github.com/tryhungry org holds only forks of third-party libraries.
  evidence:
  - status: 404
    url: https://api.tryhungry.com/openapi.json
  - status: 404
    url: https://api.tryhungry.com/graphql
  - status: 404
    url: https://api.tryhungry.com/.well-known/agent-card.json
  - status: 404
    url: https://tryhungry.com/llms.txt
  - status: 200
    url: https://tryhungry.com/sitemap.xml
  - status: 200
    url: https://tryhungry.github.io/techreleasenotes/
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: 'HUNGRY (Hungry Marketplace, Inc.) is an Arlington, Virginia workplace food platform that connects corporate clients to a curated network of independent chefs and local restaurants. Founded in 2016 by Jeff Grass, Eman Pahlavani and Shy Pahlevani, it operates four product lines — office catering, Group Order individual meal pre-ordering, live events and chef pop-ups, and snacks and pantry — plus HUNGRY Last Mile, its own delivery and logistics arm. The platform runs its own admin, chef/food-partner dashboard, client admin dashboard, ops captain app and consumer ordering marketplace across 24 US cities and, following the February 2026 merger with Toronto-based hungerhub, more than ten Canadian markets. Earlier acquisitions include NatureBox and Garten. HUNGRY publishes no public developer program: the backing API at api.tryhungry.com is a private first-party service for its own web and mobile clients, and no OpenAPI, GraphQL SDL, AsyncAPI, SDK or partner API reference is published
  anywhere on its public surface. The company does publish a dated, public engineering release-notes site, which is the only machine-adjacent technical artifact it makes available.'
image: https://tryhungry.com/_astro/hungry-logo.BlRuMDC-.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.tryhungry.com over HTTP.
  name: HUNGRY MCP Server
  slug: hungry
modified: '2026-10-06'
name: HUNGRY
nav: Providers
network: true
overview: 'HUNGRY is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Catering, Marketplace, and Logistics.


  HUNGRY''s developer surface includes engineering blog, support, changelog, release notes, and 13 more developer resources.'
plans:
- name: HUNGRY Plans Pricing
  plan_count: 0
  slug: hungry-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.75
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 53.3
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hungry/hungry-2026-09-02T145759.png
security:
- kind: domain-security
  name: HUNGRY Domain Security
  slug: hungry-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hungry
tags:
- Company
- Food and Beverage
- Catering
- Marketplace
- Logistics
- Food Delivery
- Workplace
- Hospitality
- Corporate Services
- Last Mile Delivery
website: https://tryhungry.com/
---
