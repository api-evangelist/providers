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
  href: https://artifacts.apis.io/thrive-agric/hosts/thrive-agric-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thrive-agric-hosts.yml
- group: other
  href: https://artifacts.apis.io/thrive-agric/vendors/thrive-agric-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thrive-agric-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thrive-agric/security/thrive-agric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thrive-agric-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thriveagric.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thriveagric.com/terms-of-service
- group: other
  title: ''
  type: Leadership
  url: https://thriveagric.com/management
- group: company
  title: ''
  type: Blog
  url: https://thriveagric.com/resources/hectare
- group: operate
  title: ''
  type: Support
  url: https://thriveagric.com/contact-us
- group: company
  title: ''
  type: Careers
  url: https://thriveagric.com/about-us/career-page
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ThriveAgric
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://thriveagric.com/dsarp-procedure
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/thriveagric
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thriveagric
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCCqVd5TPz6ndCfWnL5hGKSg
coverage:
  checked: '2026-12-24'
  detail: 'ThriveAgric runs no public developer program: thriveagric.com/docs and the old developers/getapi signup page are 404 shells, and the only API documentation (github.com/ThriveAgric/farms-api, 2019) points at Heroku staging hosts that now answer "No such app".'
  evidence:
  - status: 200
    url: https://thriveagric.com/
  - status: '200 (soft-404: "404: This page could not be found")'
    url: https://thriveagric.com/docs
  - status: '200 (soft-404: "404: This page could not be found")'
    url: https://www.thriveagric.com/developers/getapi
  - status: 404
    url: https://thrive-farm-tracking.herokuapp.com/
  - status: 404
    url: https://thrive-user-auth.herokuapp.com/
  - status: 200
    url: https://github.com/ThriveAgric/farms-api
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'ThriveAgric is a Nigerian agricultural technology company (Y Combinator-backed) building a network of profitable smallholder farmers across Africa. It links farmers to finance (input loans disbursed as seeds, fertilizer and services), data-driven agronomy, farm mapping, aggregation and storage, and local and global commodity markets, running its operations on an internal Agricultural Operating System (AOS) and the Fida commodity-trading platform. ThriveAgric does not currently run a public developer program: a Farm API documented in its GitHub organization in 2019 pointed at staging hosts that no longer exist.'
image: https://thriveagric.com/apple-touch-icon.png
layout: provider
modified: '2026-12-24'
name: ThriveAgric
nav: Providers
network: true
overview: 'ThriveAgric is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Africa, and Nigeria.


  ThriveAgric''s developer surface includes engineering blog, support, YouTube channel, and 11 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.06
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  provenance: null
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
  name: ThriveAgric Domain Security
  slug: thrive-agric-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: thrive-agric
tags:
- Company
- Agriculture
- AgTech
- Africa
- Nigeria
- Smallholder Farmers
- Agricultural Finance
- Commodities
website: https://thriveagric.com/
---
