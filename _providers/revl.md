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
  href: https://artifacts.apis.io/revl/hosts/revl-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/revl-hosts.yml
- group: other
  href: https://artifacts.apis.io/revl/vendors/revl-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/revl-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://revl.com/sign-up-page
- group: auth
  href: https://artifacts.apis.io/revl/security/revl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://revl.com/
- group: company
  title: ''
  type: Blog
  url: https://revl.com/blog
- group: operate
  title: ''
  type: Support
  url: https://revl.com/contact-support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.revl.com/en/knowledge
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://revl.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://revl.com/team
- group: operate
  title: ''
  type: FAQ
  url: https://revl.com/faq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/revl-x/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://revl.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Revl sells a camera, kiosk and on-site server system for attraction ride videos whose only software surfaces are an operator portal reached at a venue-local IP address (help.revl.com Operator Portal Guide) and a customer cloud portal, with no API, SDK, developer docs, llms.txt or contract on revl.com or help.revl.com.
  evidence:
  - status: 200
    url: https://revl.com/
  - status: 200
    url: https://revl.com/sitemap.xml
  - status: 200
    url: https://help.revl.com/sitemap.xml
  - status: 200
    url: https://help.revl.com/en/knowledge/operator-portal-guide
  - status: 404
    url: https://revl.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Revl Inc. (Y Combinator-backed) builds an automated video capture and sales system for adventure and amusement experiences such as alpine coasters, mountain carts, zip lines, rides and skydiving drop zones. Venues install Revl cameras, kiosks and an on-site server; guests' ride videos are recorded, matched and sold automatically, and operators manage experiences, footage, delivery and refunds through a local operator portal and a cloud portal. Revl publishes no public API, SDK or developer documentation.
image: https://static1.squarespace.com/static/5aa2cb1725bf02eebeb9f22e/t/5d0831da4be8cd00012fdb85/1560818139056/revl-sharing-logo.jpg?format=1500w
layout: provider
modified: '2026-12-23'
name: Revl
nav: Providers
network: true
overview: 'Revl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Attractions, Ride Media, and Revenue.


  Revl''s developer surface includes signup flow, engineering blog, support, FAQ, and 9 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.51
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 41.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Revl Domain Security
  slug: revl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: revl
tags:
- Video
- Attractions
- Ride Media
- Revenue
website: https://revl.com/
---
