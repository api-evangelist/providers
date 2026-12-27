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
- description: GraphQL API providing access to Goalsetter data.
  name: Goalsetter GraphQL API
  slug: goalsetter-graphql-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/goalsetter/well-known/goalsetter-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/goalsetter-blog-security.txt
- group: agent
  href: https://artifacts.apis.io/goalsetter/llms/goalsetter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goalsetter-llms.txt
- group: agent
  href: https://artifacts.apis.io/goalsetter/well-known/goalsetter-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goalsetter-well-known.yml
- group: other
  href: https://artifacts.apis.io/goalsetter/hosts/goalsetter-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goalsetter-hosts.yml
- group: other
  href: https://artifacts.apis.io/goalsetter/vendors/goalsetter-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goalsetter-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goalsetter.com/pages/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goalsetter.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.goalsetter.com/blogs/news
- group: company
  title: ''
  type: Blog
  url: https://blog.goalsetter.com/
- group: auth
  href: https://artifacts.apis.io/goalsetter/security/goalsetter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goalsetter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goalsetter.com/
created: '2026-12-02'
description: Goalsetter provides a wide range of basketball hoop products, including in‑ground, wall‑mounted, and portable systems for schools, parks, and private installations. Their catalog features adjustable hoops, signature series, and accessories such as backboards, pole padding, and installation guides. The company offers resources for dealers and installers, a blog with coaching tips, and customer support through detailed manuals and FAQs. Goalsetter aims to deliver quality sports equipment for players of all ages and skill levels.
image: https://cdn.shopify.com/s/files/1/0565/3381/1371/files/goalsetter_logo.png?height=628&pad_color=ffffff&v=1626457699&width=1200
layout: provider
modified: '2026-12-02'
name: Goalsetter
nav: Providers
network: true
overview: 'Goalsetter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sports, Equipment, Basketball, Hoops, and Retail.


  Goalsetter''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 13.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.85
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 85.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goalsetter/goalsetter-2026-12-08T212626.png
security:
- kind: domain-security
  name: Goalsetter Domain Security
  slug: goalsetter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goalsetter
tags:
- Sports
- Equipment
- Basketball
- Hoops
- Retail
website: https://www.goalsetter.com/
---
