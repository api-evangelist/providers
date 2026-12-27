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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/promotionpros-com/llms/promotionpros-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/promotionpros-com-llms.txt
- group: other
  href: https://artifacts.apis.io/promotionpros-com/hosts/promotionpros-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/promotionpros-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/promotionpros-com/vendors/promotionpros-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/promotionpros-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/promotionpros-com/security/promotionpros-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promotionpros-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.promotionpros.com/
- group: company
  title: ''
  type: Blog
  url: https://www.promotionpros.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.promotionpros.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.promotionpros.com/terms-of-use
created: '2026-11-21'
description: Promotion Pros is a custom promotional products and branded merchandise provider offering a wide range of items such as apparel, accessories, office supplies, and awards. With over 75,000 products and a focus on personalized support, they serve businesses looking to enhance brand awareness and customer loyalty through high‑quality promotional items.
layout: provider
modified: '2026-11-21'
name: Promotion Pros
nav: Providers
network: true
overview: 'Promotion Pros is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Promotional Products, Branded Merchandise, E-Commerce, and Custom Apparel.


  Promotion Pros'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.22
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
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
security:
- kind: domain-security
  name: Promotion Pros Domain Security
  slug: promotionpros-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: promotionpros-com
tags:
- Company
- Promotional Products
- Branded Merchandise
- E-Commerce
- Custom Apparel
website: https://www.promotionpros.com/
---
