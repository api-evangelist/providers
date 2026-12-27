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
- description: GraphQL API for SlideBelts
  name: SlideBelts API
  slug: slidebelts-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/slidebelts/llms/slidebelts-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slidebelts-llms.txt
- group: agent
  href: https://artifacts.apis.io/slidebelts/well-known/slidebelts-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slidebelts-well-known.yml
- group: other
  href: https://artifacts.apis.io/slidebelts/hosts/slidebelts-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/slidebelts-hosts.yml
- group: other
  href: https://artifacts.apis.io/slidebelts/vendors/slidebelts-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/slidebelts-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slidebelts.com/pages/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://slidebelts.com/pages/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slidebelts.com/pages/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.slidebelts.com/account/login
- group: company
  title: ''
  type: Blog
  url: https://slidebelts.com/blogs/blog
- group: auth
  href: https://artifacts.apis.io/slidebelts/security/slidebelts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slidebelts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slidebelts.com
created: '2026-12-21'
description: SlideBelts designs and sells rugged, adjustable ratchet belts and related survival accessories. Founded in 2004, the company grew from a classroom gift into a brand offering belts, watches, wallets, and outdoor gear. Their products emphasize durability, modularity, and a hole‑free ratchet system for reliable wear in demanding conditions.
image: https://slidebelts.com/cdn/shop/files/SBxBT-Logo-Final-Black.png?v=16228578637370966222
layout: provider
modified: '2026-12-21'
name: SlideBelts
nav: Providers
network: true
overview: 'SlideBelts is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Belts, Watches, Wallets, and Accessories.


  SlideBelts'' developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 13.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.62
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SlideBelts Domain Security
  slug: slidebelts-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: slidebelts
tags:
- Belts
- Watches
- Wallets
- Accessories
website: https://slidebelts.com
---
