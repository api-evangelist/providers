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
- description: GraphQL API for Oatsovernight providing access to shop policies and FAQs.
  name: Oatsovernight API
  slug: oatsovernight-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/oatsovernight/llms/oatsovernight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oatsovernight-llms.txt
- group: agent
  href: https://artifacts.apis.io/oatsovernight/well-known/oatsovernight-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oatsovernight-well-known.yml
- group: other
  href: https://artifacts.apis.io/oatsovernight/hosts/oatsovernight-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oatsovernight-hosts.yml
- group: other
  href: https://artifacts.apis.io/oatsovernight/vendors/oatsovernight-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oatsovernight-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oatsovernight.com/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oatsovernight.com/pages/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://oatsovernight.com/blogs/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OatsOvernight
- group: auth
  href: https://artifacts.apis.io/oatsovernight/security/oatsovernight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oatsovernight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oatsovernight.com/
created: '2026-12-17'
description: Oatsovernight provides a subscription-based service delivering ready-to-eat oatmeal meals, focusing on convenience, nutrition, and taste. Customers can order a variety of oatmeal flavors and receive them overnight, with options for dietary preferences such as gluten‑free, high‑protein, and vegan. The company emphasizes sustainable sourcing, quick preparation, and flexible delivery schedules, catering to busy professionals and health‑conscious consumers seeking a hassle‑free breakfast solution.
image: https://oatsovernight.com/cdn/shop/files/oats-overnight-og-meta.jpg?crop=center&height=630&v=1758919211&width=1200
layout: provider
modified: '2026-12-17'
name: Oatsovernight
nav: Providers
network: true
overview: Oatsovernight is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Food, Subscription, Breakfast, and Health.
random_paper: 21
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 10.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.05
  coverage:
    artifact_dirs: 8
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
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oatsovernight Domain Security
  slug: oatsovernight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oatsovernight
tags:
- Food
- Subscription
- Breakfast
- Health
website: https://oatsovernight.com/
---
