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
api_count: 1
apis:
- description: Mozza Foods does not publish a public API. The website provides product information but no developer program.
  name: Mozza Foods API
  slug: mozza-foods-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/mozza-foods/hosts/mozza-foods-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mozza-foods-hosts.yml
- group: other
  href: https://artifacts.apis.io/mozza-foods/vendors/mozza-foods-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mozza-foods-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mozza-foods/security/mozza-foods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mozza-foods-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mozzafoods.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mozzafoods.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mozzafoods.com/termsandconditions
coverage:
  checked: '2026-12-16'
  detail: Mozza Foods website provides product information but no public API or developer documentation.
  evidence:
  - status: 0
    url: https://api.mozzafoods.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Mozza Foods develops plant‑based micellar casein, a sustainable dairy protein grown in soybeans. The company aims to provide a second source of casein for dairy manufacturers, enabling cheese and other dairy products to be made without animal milk while using existing production lines. Mozza focuses on performance, cost parity, and supply scalability, targeting dairy producers seeking consistent functional ingredients.
image: http://static1.squarespace.com/static/69c12a88e7de68600157c378/t/69d8eea25d7ce64472554cf5/1775824546095/MOZZA-SOCIALS_post3-5.png?format=1500w
layout: provider
modified: '2026-12-16'
name: Mozza Foods
nav: Providers
network: true
overview: Mozza Foods is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Tech, Plant-Based, Dairy Alternative, and Biotechnology.
random_paper: 25
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.59
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mozza Foods Domain Security
  slug: mozza-foods-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mozza-foods
tags:
- Company
- Food Tech
- Plant-Based
- Dairy Alternative
- Biotechnology
website: https://www.mozzafoods.com/
---
