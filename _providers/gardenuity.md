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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/gardenuity/llms/gardenuity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gardenuity-llms.txt
- group: agent
  href: https://artifacts.apis.io/gardenuity/well-known/gardenuity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gardenuity-well-known.yml
- group: other
  href: https://artifacts.apis.io/gardenuity/hosts/gardenuity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gardenuity-hosts.yml
- group: other
  href: https://artifacts.apis.io/gardenuity/vendors/gardenuity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gardenuity-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gardenuity.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gardenuity.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://gardenuity.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://gardenuity.com/account/login
- group: company
  title: ''
  type: Blog
  url: https://blog.gardenuity.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Gardenuity
- group: auth
  href: https://artifacts.apis.io/gardenuity/security/gardenuity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gardenuity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gardenuity.com/
created: '2026-12-02'
description: Gardenuity is a consumer‑focused brand offering a wide range of patio container garden kits, indoor plant collections, and subscription services that enable anyone to grow fresh produce and decorative plants at home. Their product line includes ready‑to‑plant kits, micro‑green trays, seasonal bulb collections, and a digital gift‑card system, all designed for easy indoor or outdoor gardening. Gardenuity emphasizes sustainability, convenience, and well‑being, providing detailed growing guides, a quiz to match customers with suitable kits, and a subscription model that delivers new plants and supplies regularly.
image: http://gardenuity.com/cdn/shop/files/landing-image-option-2.jpg?v=1753815602
layout: provider
modified: '2026-12-02'
name: Gardenuity
nav: Providers
network: true
overview: 'Gardenuity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gardening, E-Commerce, Subscription, and Homes.


  Gardenuity''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.51
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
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
screenshot: https://apis.io/screenshots/gardenuity/gardenuity-2026-12-08T211421.png
security:
- kind: domain-security
  name: Gardenuity Domain Security
  slug: gardenuity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gardenuity
tags:
- Company
- Gardening
- E-Commerce
- Subscription
- Homes
- Sustainability
website: https://gardenuity.com/
---
