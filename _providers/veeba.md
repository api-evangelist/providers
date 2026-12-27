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
- description: GraphQL API discovered at https://veeba.in/api/graphql
  name: Veeba GraphQL API
  slug: veeba-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/veeba/llms/veeba-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veeba-llms.txt
- group: agent
  href: https://artifacts.apis.io/veeba/well-known/veeba-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veeba-well-known.yml
- group: other
  href: https://artifacts.apis.io/veeba/hosts/veeba-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/veeba-hosts.yml
- group: other
  href: https://artifacts.apis.io/veeba/vendors/veeba-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/veeba-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veeba.in/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veeba.in/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://veeba.in/blogs/news
- group: auth
  href: https://artifacts.apis.io/veeba/security/veeba-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veeba-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veeba.in
created: '2026-12-24'
description: Veeba is one of the best sauce manufacturers in India, offering a variety of delicious sauces to enhance the taste of food. It operates an online store and provides product information, recipes, and brand details through its website.
image: http://veeba.in/cdn/shop/files/Veeba_Logo-01_339ff559-529c-4779-a803-d11aa071df4a.png?v=1746788745
layout: provider
modified: '2026-12-24'
name: Veeba
nav: Providers
network: true
overview: Veeba is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sauce, Food, Manufacturing, India, and E-Commerce.
random_paper: 35
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Veeba Domain Security
  slug: veeba-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: veeba
tags:
- Sauce
- Food
- Manufacturing
- India
- E-Commerce
website: https://veeba.in
---
