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
- description: GraphQL endpoint providing access to Erbaviva data.
  name: Erbaviva GraphQL API
  slug: erbaviva-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/erbaviva/llms/erbaviva-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/erbaviva-llms.txt
- group: agent
  href: https://artifacts.apis.io/erbaviva/well-known/erbaviva-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/erbaviva-well-known.yml
- group: other
  href: https://artifacts.apis.io/erbaviva/hosts/erbaviva-hosts.yml
  title: ''
  type: Hosts
  url: hosts/erbaviva-hosts.yml
- group: other
  href: https://artifacts.apis.io/erbaviva/vendors/erbaviva-vendors.yml
  title: ''
  type: Vendors
  url: vendors/erbaviva-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://erbaviva.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/erbaviva/security/erbaviva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/erbaviva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://erbaviva.com
- group: company
  title: ''
  type: About
  url: https://erbaviva.com/pages/our-story
- group: operate
  title: ''
  type: Contact
  url: https://erbaviva.com/pages/contact-us
- group: company
  title: ''
  type: Blog
  url: https://erbaviva.com/blogs/the-conscious-decision
- group: commercial
  title: ''
  type: TermsOfService
  url: https://erbaviva.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://erbaviva.com/policies/privacy-policy
- group: other
  title: ''
  type: ShippingPolicy
  url: https://erbaviva.com/pages/shipping-policy
created: '2026-12-01'
description: Erbaviva is a USDA Certified Organic skin‑care brand offering a full line of gentle, cruelty‑free products for babies, mothers, and families. Their ecommerce site provides detailed product information, an about page, certifications, and policies, reflecting a commitment to organic ingredients, sustainability, and community engagement.
image: http://erbaviva.com/cdn/shop/files/baby_butter_3.5_872_026e4d6b-b40f-4777-b827-105607406dd3.jpg?v=1759250244
layout: provider
modified: '2026-12-01'
name: Erbaviva
nav: Providers
network: true
overview: 'Erbaviva is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Skincare, Organic, E-Commerce, and Cruelty Free.


  Erbaviva''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 8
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
    artifact_dirs: 11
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
security:
- kind: domain-security
  name: Erbaviva Domain Security
  slug: erbaviva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: erbaviva
tags:
- Company
- Skincare
- Organic
- E-Commerce
- Cruelty Free
- Family
website: https://erbaviva.com
---
