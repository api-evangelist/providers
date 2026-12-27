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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/fitiny-com/llms/fitiny-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fitiny-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fitiny-com/well-known/fitiny-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fitiny-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fitiny-com/hosts/fitiny-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fitiny-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fitiny-com/vendors/fitiny-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fitiny-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fitiny.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fitiny.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://fitiny.com/blogs/news
- group: docs
  title: ''
  type: Documentation
  url: https://fitiny.com/blogs/guides
- group: auth
  href: https://artifacts.apis.io/fitiny-com/security/fitiny-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fitiny-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fitiny.com/
coverage:
  checked: '2026-11-08'
  detail: Documentation is public but provides no machine‑readable OpenAPI, GraphQL SDL, or other contract.
  evidence:
  - status: 404
    url: https://fitiny.com/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Fitiny is an online retailer specializing in high-quality 925 sterling silver moissanite jewelry, offering a wide selection of rings, magnetic earrings, pendants, necklaces, and chains. The company focuses on VVS-grade moissanite stones set in classic and contemporary designs, catering to customers seeking affordable luxury and lasting sparkle. Their e‑commerce platform provides detailed product descriptions, high‑resolution images, and secure checkout powered by Shopify.
image: http://fitiny.com/cdn/shop/files/Fitiny_Logo-New_York_-20241224_1ffd187b-e920-4be1-88ba-b65c4dd6ef64_grande.png?v=1754365019
layout: provider
modified: '2026-11-08'
name: Fitiny
nav: Providers
network: true
overview: 'Fitiny is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Jewelry, E-Commerce, Retail, Moissanite, and Sterling Silver.


  Fitiny''s developer surface includes documentation and 9 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.31
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fitiny Domain Security
  slug: fitiny-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fitiny-com
tags:
- Jewelry
- E-Commerce
- Retail
- Moissanite
- Sterling Silver
website: https://fitiny.com/
---
