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
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/once-upon-a-farm/llms/once-upon-a-farm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/once-upon-a-farm-llms.txt
- group: agent
  href: https://artifacts.apis.io/once-upon-a-farm/well-known/once-upon-a-farm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/once-upon-a-farm-well-known.yml
- group: other
  href: https://artifacts.apis.io/once-upon-a-farm/hosts/once-upon-a-farm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/once-upon-a-farm-hosts.yml
- group: other
  href: https://artifacts.apis.io/once-upon-a-farm/vendors/once-upon-a-farm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/once-upon-a-farm-vendors.yml
- group: auth
  href: https://artifacts.apis.io/once-upon-a-farm/security/once-upon-a-farm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/once-upon-a-farm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/once-upon-a-farm/security/once-upon-a-farm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/once-upon-a-farm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onceuponafarmorganics.com
- group: company
  title: ''
  type: Blog
  url: https://onceuponafarmorganics.com/blogs/upon-a-blog
- group: operate
  title: ''
  type: Support
  url: https://onceuponafarm.kustomer.help/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onceuponafarmorganics.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onceuponafarmorganics.com/pages/privacy-policy
coverage:
  checked: '2026-12-17'
  detail: The GraphQL endpoint returns Shopify Storefront schema, indicating the site uses Shopify as a tenant platform, not a provider API.
  evidence:
  - status: 200
    url: https://onceuponafarmorganics.com/api/graphql
  reason: tenant-only
  state: none
created: '2026-12-17'
description: Once Upon A Farm is a consumer food brand offering organic baby and toddler foods, snacks, and meals. The company focuses on clean ingredients, sustainability, and convenient subscription boxes for families. Their product line includes refrigerated pouches, bars, frozen meals, and pantry snacks, all marketed as non-GMO, gluten‑free, and free from artificial additives. The brand emphasizes safety, quality, and transparency, providing detailed sourcing information and nutritional data to help parents make informed choices for their children.
image: http://onceuponafarmorganics.com/cdn/shop/files/once_upon_a_farm_baby_food_delivered.jpg?v=1657912781&width=1200
layout: provider
modified: '2026-12-17'
name: Once Upon A Farm
nav: Providers
network: true
overview: 'Once Upon A Farm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Organic, Baby, and Snacks.


  Once Upon A Farm''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 11.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.42
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Once Upon A Farm Domain Security
  slug: once-upon-a-farm-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Once Upon A Farm Vulnerability Disclosure
  slug: once-upon-a-farm-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: once-upon-a-farm
tags:
- Company
- Food
- Organic
- Baby
- Snacks
website: https://onceuponafarmorganics.com
---
