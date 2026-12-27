---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
- group: commercial
  href: https://artifacts.apis.io/plura-formerly-bloom-community/plans/plura-formerly-bloom-community-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plura-formerly-bloom-community-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/plura-formerly-bloom-community/hosts/plura-formerly-bloom-community-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plura-formerly-bloom-community-hosts.yml
- group: auth
  href: https://artifacts.apis.io/plura-formerly-bloom-community/security/plura-formerly-bloom-community-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plura-formerly-bloom-community-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.heyplura.com
- group: company
  title: ''
  type: Blog
  url: https://heyplura.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://heyplura.com/membership
- group: operate
  title: ''
  type: Support
  url: https://heyplura.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heyplura.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heyplura.com/terms-of-service
- group: other
  title: ''
  type: Leadership
  url: https://heyplura.com/team
- group: company
  title: ''
  type: Newsroom
  url: https://heyplura.com/press
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://heyplura.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Plura is a consumer events and dating app; heyplura.com has no developer, API or docs pages (/developers and /api return 404), its /llms.txt is an HTML marketing page, api.heyplura.com does not resolve, and the only other advertised host is the organizer login at plra.io/manage.
  evidence:
  - status: 200
    url: https://www.heyplura.com
  - status: 404
    url: https://heyplura.com/developers
  - status: 404
    url: https://heyplura.com/api
  - status: 200
    url: https://heyplura.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Plura (Together Project, Inc., d/b/a Plura; formerly Bloom Community) is a Y Combinator-backed consumer platform, on iOS, Android and the web, for discovering, hosting and ticketing events in alternative, queer, polyamorous, kink, wellness and creative communities, with friendship and dating features and a Plura+ premium membership. Organizers list events and sell tickets through its event management system. Plura publishes no public developer API, SDK or machine-readable contract.
image: https://heyplura.com/lib_QYpvDeTFJUyyRlZU/woij8ue330y25zuk.jpg?w=1200&h=630&fit=crop
layout: provider
modified: '2026-12-23'
name: Plura
nav: Providers
network: true
overview: 'Plura is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Event, Ticketing, Social Network, and Dating.


  Plura''s developer surface includes engineering blog, pricing, support, and 9 more developer resources.'
plans:
- name: Plura Plans Pricing
  plan_count: 1
  slug: plura-formerly-bloom-community-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 15.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.83
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Plura Domain Security
  slug: plura-formerly-bloom-community-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plura-formerly-bloom-community
tags:
- Company
- Event
- Ticketing
- Social Network
- Dating
- Community
- LGBTQ
website: https://www.heyplura.com
---
