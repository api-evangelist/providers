---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/teamout/plans/teamout-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teamout-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/teamout/hosts/teamout-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/teamout-hosts.yml
- group: other
  href: https://artifacts.apis.io/teamout/vendors/teamout-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/teamout-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teamout
- group: auth
  href: https://artifacts.apis.io/teamout/security/teamout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teamout-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.teamout.com/
- group: company
  title: ''
  type: Blog
  url: https://www.teamout.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.teamout.com/get-started
- group: start
  title: ''
  type: Login
  url: https://app.teamout.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.teamout.com/venuesourcing
- group: operate
  title: ''
  type: Support
  url: https://www.teamout.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.teamout.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teamout.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/teamoutting
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.teamout.com/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.teamout.com/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.teamout.com/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: TeamOut is a corporate retreat and event planning service whose site, sitemap and GitHub org (github.com/teamout, no public repos) expose no API, docs or developer program; api., docs. and developers.teamout.com do not resolve and app.teamout.com redirects to a customer login.
  evidence:
  - status: 200
    url: https://www.teamout.com/
  - status: 200
    url: https://www.teamout.com/sitemap.xml
  - status: 200
    url: https://app.teamout.com/
  - status: 404
    url: https://www.teamout.com/llms.txt
  - status: 200
    url: https://github.com/teamout
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: TeamOut (TeamOut Inc., San Francisco, founded 2021, Y Combinator-backed) is a corporate event platform that sources venues and plans company retreats, offsites, sales kickoffs, incentive trips, conferences and client events, combining an AI venue-sourcing assistant with human planners. It publishes no public developer API; its web app at app.teamout.com is customer-only.
image: https://cdn.prod.website-files.com/61eb3f79cfe8dd88c03507ed/6555135cce14af005250678f_1.1.%402x.png
layout: provider
modified: '2026-12-24'
name: TeamOut
nav: Providers
network: true
overview: 'TeamOut is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Corporate Events, Event Planning, Travel, and Venue Sourcing.


  TeamOut''s developer surface includes engineering blog, getting-started guide, pricing, support, and 13 more developer resources.'
plans:
- name: TeamOut Plans Pricing
  plan_count: 4
  slug: teamout-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: TeamOut Rate Limits
  slug: teamout-rate-limits
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 21.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TeamOut Domain Security
  slug: teamout-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: teamout
tags:
- Company
- Corporate Events
- Event Planning
- Travel
- Venue Sourcing
- Team Building
- Artificial Intelligence
website: https://www.teamout.com/
---
