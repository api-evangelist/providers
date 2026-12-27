---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/profitero/hosts/profitero-hosts.yml
  title: ''
  type: Hosts
  url: hosts/profitero-hosts.yml
- group: build
  href: https://artifacts.apis.io/profitero/integrations/profitero-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/profitero-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/profitero/vendors/profitero-vendors.yml
  title: ''
  type: Vendors
  url: vendors/profitero-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.profitero.com/press
- group: company
  title: ''
  type: Website
  url: https://www.profitero.com
- group: company
  title: ''
  type: Blog
  url: https://www.profitero.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.profitero.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.profitero.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.profitero.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/profitero
- group: auth
  href: https://artifacts.apis.io/profitero/security/profitero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/profitero-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/profitero/rate-limits/profitero-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/profitero-rate-limits.yml
coverage:
  checked: '2026-08-12'
  detail: 'Profitero''s CEO states on the company blog that technology partners "integrate directly with Profitero via API", but no reference for it exists on any public host — every surface that could carry it is a login: app.profitero.com 301s every path to /login.html, docs.profitero.com 302s to an internal Google Drive workspace, and help.profitero.com is a private Zendesk whose article API returns 401.'
  evidence:
  - status: 200
    url: https://www.profitero.com/blog/2020-09-why-we-launched-an-open-commerce-ecosystem-qa-with-profitero-ceo-bryan-wiener
  - status: 301
    url: https://app.profitero.com/api-docs
  - status: 302
    url: http://docs.profitero.com/
  - status: 401
    url: https://help.profitero.com/api/v2/help_center/en-us/articles.json
  - status: 404
    url: https://www.profitero.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-07-17'
description: Profitero+ is an eCommerce data, technology and services platform that helps consumer brands measure and grow their digital shelf presence across major retailers including Amazon, Walmart, Tesco and Target. It combines digital shelf analytics, Amazon sales and share measurement, content optimisation, retail media activation (Shelf Intelligent Media) and managed services, monitoring more than 1,400 retailer sites in 70+ countries for over 9,000 global brands. Founded in Dublin in 2010 and acquired by Publicis Groupe in March 2022, it now operates inside Publicis Commerce. Profitero was surfaced as a portfolio company of Seedcamp and added to the API Evangelist network. A partner API does exist — Profitero's own CEO wrote in 2020 that technology partners such as Kenshoo and Pacvue "integrate directly with Profitero via API" — but the company publishes no developer portal, API reference, OpenAPI or AsyncAPI definition, GraphQL endpoint, Postman collection, MCP server, agent card
  or SDK on any public host, and no pricing. Access runs through the Open Commerce Ecosystem partner programme and a sales demo request.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/profitero.png
layout: provider
modified: '2026-08-12'
name: Profitero
nav: Providers
network: true
overview: 'Profitero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Digital Shelf, Retail Analytics, and Retail Media.


  Profitero''s developer surface includes engineering blog, support, and 10 more developer resources.'
plans:
- name: Profitero Plans Pricing
  plan_count: 0
  slug: profitero-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Profitero Rate Limits
  slug: profitero-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 10.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.63
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 9.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/profitero/profitero-2026-09-02T152123.png
security:
- kind: domain-security
  name: Profitero Domain Security
  slug: profitero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: profitero
tags:
- Company
- E-Commerce
- Digital Shelf
- Retail Analytics
- Retail Media
- Consumer Brand
- Marketing Analytics
- Commerce Intelligence
- Publicis Groupe
website: https://www.profitero.com
---
