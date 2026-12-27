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
- description: API for Forager Project providing data access via GraphQL.
  name: Forager Project API
  slug: forager-project-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/forager-project/llms/forager-project-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forager-project-llms.txt
- group: agent
  href: https://artifacts.apis.io/forager-project/well-known/forager-project-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/forager-project-well-known.yml
- group: other
  href: https://artifacts.apis.io/forager-project/hosts/forager-project-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forager-project-hosts.yml
- group: other
  href: https://artifacts.apis.io/forager-project/vendors/forager-project-vendors.yml
  title: ''
  type: Vendors
  url: vendors/forager-project-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foragerproject.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foragerproject.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://foragerproject.com/pages/press
- group: company
  title: ''
  type: Blog
  url: https://foragerproject.com/blogs/blog
- group: auth
  href: https://artifacts.apis.io/forager-project/security/forager-project-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forager-project-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foragerproject.com/
created: '2026-12-01'
description: Forager Project is a plant‑based dairy alternative brand that creates organic, vegan yogurts, milks, creams, and other dairy‑free products. Founded in 2012, the company aims to flip the planet to 80% plant dairy and 20% cow dairy, emphasizing clean ingredients, sustainability, and direct‑to‑consumer manufacturing. Their product line includes cashew‑based yogurts, kefir, sour cream, oat milk, and plant‑based cheese alternatives, marketed to vegans, flexitarians, and health‑conscious consumers.
image: http://foragerproject.com/cdn/shop/files/Social_Media_Cover.jpg?v=1756396004&width=1200
layout: provider
modified: '2026-12-01'
name: Forager Project
nav: Providers
network: true
overview: 'Forager Project is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Plant-Based, Dairy-free, and Consumer Goods.


  Forager Project''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.54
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
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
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
screenshot: https://apis.io/screenshots/forager-project/forager-project-2026-12-08T210412.png
security:
- kind: domain-security
  name: Forager Project Domain Security
  slug: forager-project-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: forager-project
tags:
- Company
- Food
- Plant-Based
- Dairy-free
- Consumer Goods
website: https://foragerproject.com/
---
