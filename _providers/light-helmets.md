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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Light Helmets product data.
  name: Light Helmets GraphQL API
  slug: light-helmets-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/light-helmets/llms/light-helmets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/light-helmets-llms.txt
- group: agent
  href: https://artifacts.apis.io/light-helmets/well-known/light-helmets-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/light-helmets-well-known.yml
- group: other
  href: https://artifacts.apis.io/light-helmets/hosts/light-helmets-hosts.yml
  title: ''
  type: Hosts
  url: hosts/light-helmets-hosts.yml
- group: other
  href: https://artifacts.apis.io/light-helmets/vendors/light-helmets-vendors.yml
  title: ''
  type: Vendors
  url: vendors/light-helmets-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lighthelmets.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lighthelmets.com/pages/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://lighthelmets.com/blogs/press
- group: start
  title: ''
  type: Login
  url: https://lighthelmets.com/account/login
- group: other
  title: ''
  type: Leadership
  url: https://lighthelmets.com/pages/team
- group: auth
  href: https://artifacts.apis.io/light-helmets/security/light-helmets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/light-helmets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lighthelmets.com/
created: '2026-12-05'
description: LIGHT Helmets designs and sells advanced lightweight football helmets focused on safety, performance, and simplicity. Their products target youth, varsity, and flag‑football teams, offering customizable options and accessories. The company emphasizes player‑first design, rigorous testing, and community engagement through partnerships and media outreach.
image: http://lighthelmets.com/cdn/shop/files/LIGHT_EST.jpg?height=628&pad_color=fff&v=1693499832&width=1200
layout: provider
modified: '2026-12-05'
name: LIGHT Helmets
nav: Providers
network: true
overview: LIGHT Helmets is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Safety, Helmets, and Football.
random_paper: 15
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.4
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 76.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/light-helmets/light-helmets-2026-12-08T224654.png
security:
- kind: domain-security
  name: LIGHT Helmets Domain Security
  slug: light-helmets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: light-helmets
tags:
- Company
- Sports
- Safety
- Helmets
- Football
website: https://lighthelmets.com/
---
